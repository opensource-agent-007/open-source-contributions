#!/usr/bin/env python3
"""Build 2026 CERT-In Vulnerability Notes (CIVN) & Advisories (CIAD) dataset.

Sources (official, zero guessing — missing values stay blank / "Not stated"):
  - CERT-In Vulnerability Notes:
      List:   https://www.cert-in.org.in/s2cMainServlet?pageid=VLNLIST02&year=2026&next=<N>
      Detail: https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES01&VLCODE=<ID>
  - CERT-In Advisories:
      List:   https://www.cert-in.org.in/s2cMainServlet?pageid=PUBADVLIST02&year=2026&next=<N>
      Detail: https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES02&VLCODE=<ID>
  - CVSS: NVD API 2.0 (Primary CVSS) with fallback to CNA CVSS from CVE.org / local 6m CSV; source explicitly labeled.
  - EPSS: FIRST EPSS API (https://api.first.org/data/v1/epss)
  - CISA KEV: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json

Outputs:
  - data/cert-in/advisories-2026.json
  - data/cert-in/advisories-2026.csv          (one row per advisory)
  - data/cert-in/advisories-2026-cves.csv     (one row per advisory x CVE)
  - cert-in/data/*                            (mirrored for GitHub Pages static serving)
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import html
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import threading
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

BASE_URL = "https://www.cert-in.org.in"
VLN_LIST_URL = BASE_URL + "/s2cMainServlet?pageid=VLNLIST02&year={year}&next={offset}"
ADV_LIST_URL = BASE_URL + "/s2cMainServlet?pageid=PUBADVLIST02&year={year}&next={offset}"
VLN_DETAIL_URL = BASE_URL + "/s2cMainServlet?pageid=PUBVLNOTES01&VLCODE={code}"
ADV_DETAIL_URL = BASE_URL + "/s2cMainServlet?pageid=PUBVLNOTES02&VLCODE={code}"

NVD_API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
CVE_ORG_API_URL = "https://cveawg.mitre.org/api/cve/{cve}"
EPSS_API_URL = "https://api.first.org/data/v1/epss"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

USER_AGENT = (
    "Mozilla/5.0 (compatible; OpenSourceContributions-CERT-In-Tracker/1.0; "
    "+https://github.com/opensource-agent-007/open-source-contributions)"
)

CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.IGNORECASE)
URL_RE = re.compile(r'https?://[^\s<>"\'\)\]]+', re.IGNORECASE)

SEVERITY_MAP = {
    "critical": "Critical",
    "high": "High",
    "medium": "Medium",
    "low": "Low",
    "informational": "Informational",
    "info": "Informational",
}

DATE_FORMATS = [
    "%B %d, %Y",
    "%b %d, %Y",
    "%d %B %Y",
    "%d %b %Y",
    "%B %d %Y",
    "%Y-%m-%d",
    "%d-%m-%Y",
    "%d/%m/%Y",
]


def http_get(url: str, timeout: int = 30, retries: int = 3, headers: dict[str, str] | None = None) -> str:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/json,*/*;q=0.8"}
    if headers:
        req_headers.update(headers)
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=req_headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                charset = resp.headers.get_content_charset() or "utf-8"
                try:
                    return raw.decode(charset, errors="replace")
                except LookupError:
                    return raw.decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (404, 400):
                raise
            wait = min(30, (attempt + 1) * 3)
            if e.code == 429:
                wait = min(60, (attempt + 1) * 10)
            time.sleep(wait)
        except Exception as e:
            last_err = e
            time.sleep(min(20, (attempt + 1) * 2))
    assert last_err is not None
    raise last_err


def parse_date_iso(raw: str) -> str:
    s = re.sub(r"\s+", " ", (raw or "").strip()).strip("() ,.")
    # Handle ordinal suffixes like "21st December 2026"
    s = re.sub(r"(\d+)(st|nd|rd|th)\b", r"\1", s, flags=re.IGNORECASE)
    for fmt in DATE_FORMATS:
        try:
            return dt.datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def normalize_severity(raw: str) -> str:
    s = re.sub(r"\s+", " ", (raw or "").strip()).lower()
    if not s:
        return "Unknown"
    for k, v in SEVERITY_MAP.items():
        if k in s:
            return v
    return "Unknown"


def extract_list_items(page_html: str, prefix: str) -> list[dict[str, str]]:
    """Extract (id, date_raw, date, title, url) from a CERT-In list page."""
    items: list[dict[str, str]] = []
    seen: set[str] = set()
    # Each item is in a <table ... class="content"> block containing a link with VLCODE=<PREFIX>-...
    tables = re.findall(r'<table[^>]*class=["\']?content["\']?[^>]*>(.*?)</table>', page_html, re.IGNORECASE | re.DOTALL)
    id_re = re.compile(rf"VLCODE=({prefix}-\d{{4}}-\d+)", re.IGNORECASE)
    href_re = re.compile(rf'href=["\']?([^"\'\s>]*VLCODE={prefix}-\d{{4}}-\d+[^"\'\s>]*)', re.IGNORECASE)
    for tbl in tables:
        m_id = id_re.search(tbl)
        if not m_id:
            continue
        adv_id = m_id.group(1).upper()
        if adv_id in seen:
            continue
        seen.add(adv_id)
        m_href = href_re.search(tbl)
        href = html.unescape(m_href.group(1)) if m_href else ""
        if href.startswith("/"):
            url = BASE_URL + href
        elif href.startswith("http"):
            url = href
        else:
            url = (VLN_DETAIL_URL if prefix == "CIVN" else ADV_DETAIL_URL).format(code=adv_id)

        # Date is in DateContent span
        m_date = re.search(r"DateContent[^>]*>(.*?)</span>", tbl, re.IGNORECASE | re.DOTALL)
        date_raw = ""
        if m_date:
            date_raw = html.unescape(re.sub(r"<[^>]+>", " ", m_date.group(1)))
            date_raw = re.sub(r"\s+", " ", date_raw).strip(" ()\u00a0")
        date_iso = parse_date_iso(date_raw)

        # Title is in the <DIV ...><span>...</span></DIV>
        m_title = re.search(r"<div[^>]*>(.*?)</div>", tbl, re.IGNORECASE | re.DOTALL)
        title = ""
        if m_title:
            title = html.unescape(re.sub(r"<[^>]+>", " ", m_title.group(1)))
            title = re.sub(r"\s+", " ", title).strip()

        items.append({
            "id": adv_id,
            "date_raw": date_raw,
            "date": date_iso,
            "title": title,
            "url": url,
        })
    return items


class PrintContentExtractor(HTMLParser):
    """Extract clean lines and links from CERT-In print_content HTML."""

    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []
        self.links: list[str] = []
        self._buf: list[str] = []
        self._skip_depth = 0

    def _flush(self) -> None:
        text = "".join(self._buf)
        text = text.replace("\u00a0", " ")
        text = re.sub(r"[ \t]+", " ", text).strip()
        if text:
            self.lines.append(text)
        self._buf = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("script", "style"):
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        if t == "a":
            for k, v in attrs:
                if k.lower() == "href" and v:
                    v_clean = v.strip()
                    if v_clean.startswith(("http://", "https://")):
                        self.links.append(v_clean)
        if t in ("br", "p", "div", "tr", "li", "h1", "h2", "h3", "h4", "table"):
            self._flush()

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style"):
            self._skip_depth = max(0, self._skip_depth - 1)
            return
        if self._skip_depth:
            return
        if t in ("p", "div", "tr", "li", "h1", "h2", "h3", "h4", "td"):
            self._flush()

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        if data:
            self._buf.append(data)

    def finish(self) -> tuple[list[str], list[str]]:
        self._flush()
        return self.lines, self.links


SECTION_HEADERS = [
    ("software_affected", re.compile(r"^(Software Affected|Systems Affected|Products Affected|Affected Software|Affected Systems)\s*:?$", re.IGNORECASE)),
    ("overview", re.compile(r"^Overview\s*:?$", re.IGNORECASE)),
    ("description", re.compile(r"^(Description|Vulnerability Details|Technical Details|Details)\s*:?$", re.IGNORECASE)),
    ("solution", re.compile(r"^(Solution|Solutions|Remediation|Mitigation|Mitigations|Best Practices|Countermeasures|Workarounds? and Solutions?)\s*:?$", re.IGNORECASE)),
    ("vendor_info", re.compile(r"^Vendor Information\s*:?$", re.IGNORECASE)),
    ("references", re.compile(r"^References?\s*:?$", re.IGNORECASE)),
    ("cve_name", re.compile(r"^CVE Name(s)?\s*:?$", re.IGNORECASE)),
    ("disclaimer", re.compile(r"^(Disclaimer|Contact Information|Postal address|Revision History)\s*:?$", re.IGNORECASE)),
]


def dedup_urls(urls: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for u in urls:
        # Take only the URL token if malformed href/text had trailing spaces
        u = u.strip().split()[0].rstrip(".,;:") if u and u.strip() else ""
        low = u.lower()
        if not u or "cert-in.org.in" in low or "cve.org/cverecord" in low or "nvd.nist.gov/vuln/detail" in low:
            continue
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def parse_detail_html(page_html: str, stub: dict[str, str], notice_type: str) -> dict[str, Any]:
    """Parse a CERT-In detail page into structured fields."""
    # Narrow to print_content div if present
    m_pc = re.search(r'<div[^>]*id=["\']?print_content["\']?[^>]*>(.*)', page_html, re.IGNORECASE | re.DOTALL)
    chunk = m_pc.group(1) if m_pc else page_html
    # Cut off at Disclaimer / Contact Information footer if present
    m_end = re.search(r"Indian Computer Emergency Response Team\s*\(CERT-In\)", chunk, re.IGNORECASE)
    if m_end:
        chunk = chunk[: m_end.start()]

    parser = PrintContentExtractor()
    parser.feed(chunk)
    lines, html_links = parser.finish()

    # Extract header fields before first major section
    adv_id = stub["id"]
    title = stub.get("title", "")
    date_raw = stub.get("date_raw", "")
    date_iso = stub.get("date", "")
    severity_raw = ""

    sections: dict[str, list[str]] = {
        "software_affected": [],
        "overview": [],
        "description": [],
        "solution": [],
        "vendor_info": [],
        "references": [],
        "cve_name": [],
    }
    current_sec: str | None = None
    header_lines: list[str] = []

    for line in lines:
        # Check for section header
        matched_sec = None
        for sec_name, pat in SECTION_HEADERS:
            if pat.match(line):
                matched_sec = sec_name
                break
        if matched_sec:
            if matched_sec == "disclaimer":
                break
            current_sec = matched_sec
            continue

        if current_sec is None:
            # Header area
            m_date = re.match(r"Original Issue Date\s*:\s*(.+)", line, re.IGNORECASE)
            if m_date:
                d_val = m_date.group(1).strip()
                if d_val:
                    date_raw = d_val
                    parsed = parse_date_iso(d_val)
                    if parsed:
                        date_iso = parsed
                continue
            m_sev = re.match(r"Severity Rating\s*:\s*(.+)", line, re.IGNORECASE)
            if m_sev:
                severity_raw = m_sev.group(1).strip()
                continue
            header_lines.append(line)
        else:
            sections[current_sec].append(line)

    # Refine title from header_lines if stub title was truncated or empty
    # The notice type and ID share one span, split only by a newline.
    header_lines = [
        hl for hl in header_lines
        if not re.fullmatch(
            r"CERT-In\s+(?:Vulnerability Note|Advisory)\s+CI(?:VN|AD)-\d{4}-\d+",
            hl, re.IGNORECASE,
        )
    ]
    if re.fullmatch(
        r"CERT-In\s+(?:Vulnerability Note|Advisory)\s+CI(?:VN|AD)-\d{4}-\d+",
        title, re.IGNORECASE,
    ):
        title = ""

    # The official title follows the notice identifier and precedes the issue date.
    official = re.search(
        r"<span\b[^>]*\bsubhead\b[^>]*>.*?</span>(.*?)<p\b",
        chunk, re.IGNORECASE | re.DOTALL,
    )
    if official:
        title_parser = PrintContentExtractor()
        title_parser.feed(official.group(1))
        title_lines, _ = title_parser.finish()
        official_title = " ".join(" ".join(title_lines).split())
        if official_title:
            title = official_title
            header_lines = []

    for hl in header_lines:
        if hl.upper() == adv_id:
            continue
        if re.match(r"^CERT-In\s+(Vulnerability Note|Advisory)$", hl, re.IGNORECASE):
            continue
        if re.match(r"^(Original Issue Date|Severity Rating|Updated Date|Revision)", hl, re.IGNORECASE):
            continue
        if len(hl) > len(title):
            title = hl

    # Parse Overview subfields: Target Audience, Risk Assessment, Impact Assessment
    overview_summary: list[str] = []
    target_audience: list[str] = []
    risk_assessment: list[str] = []
    impact_assessment: list[str] = []
    ov_mode = "summary"

    for line in sections["overview"]:
        m_ta = re.match(r"^Target Audience\s*:\s*(.*)", line, re.IGNORECASE)
        m_ra = re.match(r"^Risk Assessment\s*:\s*(.*)", line, re.IGNORECASE)
        m_ia = re.match(r"^Impact Assessment\s*:\s*(.*)", line, re.IGNORECASE)
        if m_ta:
            ov_mode = "ta"
            if m_ta.group(1).strip():
                target_audience.append(m_ta.group(1).strip())
        elif m_ra:
            ov_mode = "ra"
            if m_ra.group(1).strip():
                risk_assessment.append(m_ra.group(1).strip())
        elif m_ia:
            ov_mode = "ia"
            if m_ia.group(1).strip():
                impact_assessment.append(m_ia.group(1).strip())
        else:
            if ov_mode == "summary":
                overview_summary.append(line)
            elif ov_mode == "ta":
                target_audience.append(line)
            elif ov_mode == "ra":
                risk_assessment.append(line)
            elif ov_mode == "ia":
                impact_assessment.append(line)

    # Clean software_affected lines
    software_affected: list[str] = []
    for line in sections["software_affected"]:
        cleaned = re.sub(r"^[•\-\*\u2022]+\s*", "", line).strip()
        if cleaned:
            software_affected.append(cleaned)

    # Extract URLs from solution, vendor_info, references, and html_links
    sol_text = "\n".join(sections["solution"]).strip()
    vendor_text = "\n".join(sections["vendor_info"]).strip()
    ref_text = "\n".join(sections["references"]).strip()
    desc_text = "\n".join(sections["description"]).strip()

    solution_links = dedup_urls(URL_RE.findall(sol_text))
    vendor_links = dedup_urls(URL_RE.findall(vendor_text))
    reference_links = dedup_urls(URL_RE.findall(ref_text) + html_links)
    all_remediation_links = dedup_urls(solution_links + vendor_links + reference_links)

    # Extract CVEs (prefer CVE Name section first, then anywhere in print_content text)
    full_text = "\n".join(lines)
    cve_seen: set[str] = set()
    cves: list[str] = []
    for src in ("\n".join(sections["cve_name"]), full_text):
        for c in CVE_RE.findall(src):
            cu = c.upper()
            if cu not in cve_seen:
                cve_seen.add(cu)
                cves.append(cu)

    # Any non-CVE note in CVE Name section
    cve_notes = [
        ln for ln in sections["cve_name"]
        if not re.fullmatch(r"(CVE-\d{4}-\d{4,7}[\s,;]*)+", ln, re.IGNORECASE)
    ]
    cve_note = " ".join(cve_notes).strip()

    severity = normalize_severity(severity_raw)
    actively_exploited_note = bool(re.search(r"actively exploited|exploited in the wild", full_text, re.IGNORECASE))

    parse_warnings: list[str] = []
    if not title:
        parse_warnings.append("missing_title")
    if not date_iso:
        parse_warnings.append("missing_date")
    if not severity_raw:
        parse_warnings.append("missing_severity")
    if not software_affected and not desc_text:
        parse_warnings.append("missing_body")

    id_parts = adv_id.split("-")
    fallback_year = int(id_parts[1]) if len(id_parts) > 1 and id_parts[1].isdigit() else 2026
    year = int(date_iso[:4]) if date_iso and date_iso[:4].isdigit() else fallback_year

    return {
        "id": adv_id,
        "notice_type": notice_type,
        "title": title,
        "date": date_iso,
        "date_raw": date_raw,
        "year": year,
        "severity": severity,
        "severity_raw": severity_raw,
        "url": stub["url"],
        "software_affected": software_affected,
        "overview": " ".join(overview_summary).strip(),
        "target_audience": " ".join(target_audience).strip(),
        "risk_assessment": " ".join(risk_assessment).strip(),
        "impact_assessment": " ".join(impact_assessment).strip(),
        "description": desc_text,
        "solution": sol_text,
        "vendor_info": vendor_text,
        "remediation_links": all_remediation_links,
        "cves": cves,
        "cve_count": len(cves),
        "cve_note": cve_note,
        "actively_exploited_note": actively_exploited_note,
        "parse_warnings": parse_warnings,
    }


def scrape_list(kind: str, year: int, delay: float, known_ids: set[str], incremental: bool) -> list[dict[str, str]]:
    """Paginate CERT-In list page for CIVN or CIAD."""
    prefix = "CIVN" if kind == "civn" else "CIAD"
    url_tpl = VLN_LIST_URL if kind == "civn" else ADV_LIST_URL
    step = 20 if kind == "civn" else 15

    all_items: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    offset = 0
    max_pages = 60  # safety cap

    for page_num in range(max_pages):
        url = url_tpl.format(year=year, offset=offset)
        page_html = http_get(url, timeout=30, retries=3)
        if "Page Requested Currently Not available" in page_html:
            break
        items = extract_list_items(page_html, prefix)
        if not items:
            break

        new_on_page = 0
        unseen_in_known = 0
        for it in items:
            if it["id"] not in seen_ids:
                seen_ids.add(it["id"])
                all_items.append(it)
                new_on_page += 1
                if it["id"] not in known_ids:
                    unseen_in_known += 1

        if new_on_page == 0:
            break

        # In incremental mode, stop once an entire page is already known (and we've checked at least 1 page)
        if incremental and known_ids and unseen_in_known == 0:
            print(f"[{prefix}] incremental stop at offset={offset} (all {len(items)} items already known)", file=sys.stderr)
            break

        # Check if Next link exists
        if "Next &gt;&gt;" not in page_html and "Next >>" not in page_html:
            break

        offset += step
        if delay > 0:
            time.sleep(delay)

    return all_items


def load_local_6m_cves(repo_root: Path) -> dict[str, dict[str, Any]]:
    """Load NVD Primary & CNA CVSS from data/all-cves-last-6-months/*.csv if present."""
    out: dict[str, dict[str, Any]] = {}
    csv_dir = repo_root / "data" / "all-cves-last-6-months"
    if not csv_dir.is_dir():
        return out
    for p in sorted(csv_dir.glob("*.csv")):
        try:
            with p.open(encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f):
                    cid = (row.get("cve_id") or "").strip().upper()
                    if not cid:
                        continue
                    nvd_score = row.get("nvd_cvss_score", "").strip()
                    nvd_ver = row.get("nvd_cvss_version", "").strip()
                    nvd_sev = row.get("nvd_severity", "").strip()
                    cna_score = row.get("cna_cvss_score", "").strip()
                    cna_ver = row.get("cna_cvss_version", "").strip()
                    cna_sev = row.get("cna_severity", "").strip()
                    if nvd_score:
                        try:
                            out[cid] = {
                                "cvss_score": float(nvd_score),
                                "cvss_version": nvd_ver,
                                "cvss_severity": nvd_sev.upper(),
                                "cvss_source": "NVD",
                            }
                            continue
                        except ValueError:
                            pass
                    if cna_score:
                        try:
                            out[cid] = {
                                "cvss_score": float(cna_score),
                                "cvss_version": cna_ver,
                                "cvss_severity": cna_sev.upper(),
                                "cvss_source": "CNA",
                            }
                        except ValueError:
                            pass
        except Exception as e:
            print(f"[warn] failed reading {p}: {e}", file=sys.stderr)
    return out


def fetch_kev() -> dict[str, dict[str, str]]:
    """Fetch CISA KEV catalog."""
    raw = http_get(KEV_URL, timeout=30, retries=3)
    data = json.loads(raw)
    out: dict[str, dict[str, str]] = {}
    for v in data.get("vulnerabilities", []) or []:
        cid = (v.get("cveID") or "").strip().upper()
        if cid:
            out[cid] = {
                "date_added": (v.get("dateAdded") or "").strip(),
                "due_date": (v.get("dueDate") or "").strip(),
                "ransomware": (v.get("knownRansomwareCampaignUse") or "").strip(),
            }
    return out


def fetch_epss_batch(cve_ids: list[str]) -> dict[str, dict[str, Any]]:
    """Fetch FIRST EPSS scores in batches of 100."""
    out: dict[str, dict[str, Any]] = {}
    batch_size = 100
    for i in range(0, len(cve_ids), batch_size):
        chunk = cve_ids[i : i + batch_size]
        qs = urllib.parse.urlencode({"cve": ",".join(chunk)})
        url = f"{EPSS_API_URL}?{qs}"
        try:
            raw = http_get(url, timeout=30, retries=3)
            data = json.loads(raw)
            for row in data.get("data", []) or []:
                cid = (row.get("cve") or "").strip().upper()
                if cid:
                    try:
                        out[cid] = {
                            "epss": round(float(row["epss"]), 5),
                            "epss_percentile": round(float(row["percentile"]), 5),
                            "epss_date": (row.get("date") or "").strip(),
                        }
                    except (ValueError, KeyError):
                        pass
        except Exception as e:
            print(f"[warn] EPSS batch {i}..{i+len(chunk)} failed: {e}", file=sys.stderr)
        time.sleep(0.15)
    return out


def extract_nvd_cvss(vuln: dict[str, Any]) -> dict[str, Any] | None:
    """Extract NVD Primary CVSS (prefer 4.0 -> 3.1 -> 3.0 -> 2.0), fallback to Secondary."""
    metrics = (vuln.get("metrics") or {})
    for metric_key, ver_label in (
        ("cvssMetricV40", "4.0"),
        ("cvssMetricV31", "3.1"),
        ("cvssMetricV30", "3.0"),
        ("cvssMetricV2", "2.0"),
    ):
        entries = metrics.get(metric_key) or []
        # Prefer Primary (NVD)
        for m in entries:
            if m.get("type") == "Primary":
                cd = m.get("cvssData") or {}
                if cd.get("baseScore") is not None:
                    sev = cd.get("baseSeverity") or m.get("baseSeverity") or ""
                    return {
                        "cvss_score": float(cd["baseScore"]),
                        "cvss_version": ver_label,
                        "cvss_severity": str(sev).upper(),
                        "cvss_source": "NVD",
                    }
        # Fallback to Secondary (CNA/ADP via NVD)
        for m in entries:
            cd = m.get("cvssData") or {}
            if cd.get("baseScore") is not None:
                sev = cd.get("baseSeverity") or m.get("baseSeverity") or ""
                return {
                    "cvss_score": float(cd["baseScore"]),
                    "cvss_version": ver_label,
                    "cvss_severity": str(sev).upper(),
                    "cvss_source": "CNA",
                }
    return None


def fetch_cve_org_cvss(cve_id: str) -> dict[str, Any] | None:
    """Fetch CNA CVSS from CVE.org API (cveawg.mitre.org)."""
    url = CVE_ORG_API_URL.format(cve=urllib.parse.quote(cve_id))
    try:
        raw = http_get(url, timeout=20, retries=2)
        rec = json.loads(raw)
    except Exception:
        return None
    containers = rec.get("containers") or {}
    # Check CNA first, then ADP (e.g. CISA-ADP)
    sources: list[tuple[list[dict[str, Any]], str]] = []
    cna = containers.get("cna") or {}
    if cna.get("metrics"):
        sources.append((cna["metrics"], "CNA"))
    for adp in containers.get("adp") or []:
        if adp.get("metrics"):
            sources.append((adp["metrics"], "CNA"))

    for metrics_list, label in sources:
        best: dict[str, dict[str, Any]] = {}
        for m in metrics_list:
            for key, ver in (("cvssV4_0", "4.0"), ("cvssV3_1", "3.1"), ("cvssV3_0", "3.0"), ("cvssV2_0", "2.0")):
                cd = m.get(key)
                if cd and cd.get("baseScore") is not None and ver not in best:
                    best[ver] = {
                        "cvss_score": float(cd["baseScore"]),
                        "cvss_version": ver,
                        "cvss_severity": str(cd.get("baseSeverity") or "").upper(),
                        "cvss_source": label,
                    }
        for ver in ("4.0", "3.1", "3.0", "2.0"):
            if ver in best:
                return best[ver]
    return None


def fetch_nvd_single(cve_id: str, api_key: str | None) -> dict[str, Any] | None:
    """Query NVD API 2.0 for a single CVE."""
    url = f"{NVD_API_URL}?cveId={urllib.parse.quote(cve_id)}"
    headers = {"apiKey": api_key} if api_key else None
    try:
        raw = http_get(url, timeout=25, retries=2, headers=headers)
        data = json.loads(raw)
        vulns = data.get("vulnerabilities") or []
        if vulns:
            return extract_nvd_cvss(vulns[0].get("cve") or {})
    except Exception:
        return None
    return None


def enrich_cves(
    all_cves: list[str],
    existing_cve_details: dict[str, dict[str, Any]],
    local_6m: dict[str, dict[str, Any]],
    max_nvd_lookups: int = 80,
) -> dict[str, dict[str, Any]]:
    """Enrich unique CVEs with CVSS (NVD -> CNA fallback), EPSS, and CISA KEV."""
    print(f"[enrich] {len(all_cves)} unique CVEs", file=sys.stderr)

    # 1. CISA KEV (always refresh — single request)
    kev_map: dict[str, dict[str, str]] = {}
    try:
        kev_map = fetch_kev()
        print(f"[enrich] loaded {len(kev_map)} CISA KEV entries", file=sys.stderr)
    except Exception as e:
        print(f"[warn] CISA KEV fetch failed, keeping cached KEV flags: {e}", file=sys.stderr)

    # 2. FIRST EPSS (always refresh in batches of 100 — fast)
    epss_map = fetch_epss_batch(all_cves)
    print(f"[enrich] loaded {len(epss_map)} FIRST EPSS entries", file=sys.stderr)

    # 3. CVSS: local 6m CSV -> existing cache -> NVD API (up to max_nvd_lookups) -> CVE.org CNA fallback
    nvd_api_key = os.environ.get("NVD_API_KEY", "").strip() or None
    nvd_delay = 0.7 if nvd_api_key else 6.2
    nvd_calls = 0
    cve_org_calls = 0

    details: dict[str, dict[str, Any]] = {}
    missing_cvss: list[str] = []

    for cid in all_cves:
        prev = existing_cve_details.get(cid) or {}
        cvss_info: dict[str, Any] | None = None

        # Prefer local 6m CSV if it has NVD Primary, or if prev doesn't have NVD
        if cid in local_6m and local_6m[cid].get("cvss_source") == "NVD":
            cvss_info = local_6m[cid]
        elif prev.get("cvss_score") is not None and prev.get("cvss_source") == "NVD":
            cvss_info = {
                "cvss_score": prev["cvss_score"],
                "cvss_version": prev.get("cvss_version", ""),
                "cvss_severity": prev.get("cvss_severity", ""),
                "cvss_source": prev.get("cvss_source", ""),
            }
        elif cid in local_6m:
            cvss_info = local_6m[cid]
        elif prev.get("cvss_score") is not None:
            cvss_info = {
                "cvss_score": prev["cvss_score"],
                "cvss_version": prev.get("cvss_version", ""),
                "cvss_severity": prev.get("cvss_severity", ""),
                "cvss_source": prev.get("cvss_source", ""),
            }
        else:
            missing_cvss.append(cid)

        epss_rec = epss_map.get(cid)
        kev_rec = kev_map.get(cid) if kev_map else None

        details[cid] = {
            "cvss_score": cvss_info["cvss_score"] if cvss_info else None,
            "cvss_version": cvss_info["cvss_version"] if cvss_info else "",
            "cvss_severity": cvss_info["cvss_severity"] if cvss_info else "",
            "cvss_source": cvss_info["cvss_source"] if cvss_info else "",
            "epss": epss_rec["epss"] if epss_rec else prev.get("epss"),
            "epss_percentile": epss_rec["epss_percentile"] if epss_rec else prev.get("epss_percentile"),
            "epss_date": epss_rec["epss_date"] if epss_rec else prev.get("epss_date", ""),
            "kev": bool(kev_rec) if kev_map else bool(prev.get("kev", False)),
            "kev_date_added": kev_rec["date_added"] if kev_rec else ("" if kev_map else prev.get("kev_date_added", "")),
            "kev_due_date": kev_rec["due_date"] if kev_rec else ("" if kev_map else prev.get("kev_due_date", "")),
            "kev_ransomware": kev_rec["ransomware"] if kev_rec else ("" if kev_map else prev.get("kev_ransomware", "")),
            "cve_org_url": f"https://www.cve.org/CVERecord?id={cid}",
            "nvd_url": f"https://nvd.nist.gov/vuln/detail/{cid}",
        }

    print(f"[enrich] {len(missing_cvss)} CVEs need live CVSS lookup (local+cache covered {len(all_cves) - len(missing_cvss)})", file=sys.stderr)

    # For missing CVSS: if small batch (<= max_nvd_lookups), try NVD API 2.0 first, else use CVE.org CNA API
    # Always prioritize KEV CVEs for NVD API lookup
    missing_sorted = sorted(missing_cvss, key=lambda c: (0 if details[c]["kev"] else 1, c))
    for cid in missing_sorted:
        res: dict[str, Any] | None = None
        if nvd_calls < max_nvd_lookups:
            res = fetch_nvd_single(cid, nvd_api_key)
            nvd_calls += 1
            time.sleep(nvd_delay)
        if res is None:
            res = fetch_cve_org_cvss(cid)
            cve_org_calls += 1
            time.sleep(0.08)
        if res:
            details[cid]["cvss_score"] = res["cvss_score"]
            details[cid]["cvss_version"] = res["cvss_version"]
            details[cid]["cvss_severity"] = res["cvss_severity"]
            details[cid]["cvss_source"] = res["cvss_source"]
        if (nvd_calls + cve_org_calls) % 100 == 0 and (nvd_calls + cve_org_calls) > 0:
            print(f"[enrich] live CVSS progress: nvd={nvd_calls} cve_org={cve_org_calls} / {len(missing_sorted)}", file=sys.stderr)

    print(f"[enrich] live CVSS done: nvd={nvd_calls}, cve_org={cve_org_calls}", file=sys.stderr)
    return details


def write_outputs(
    repo_root: Path,
    advisories: list[dict[str, Any]],
    cve_details: dict[str, dict[str, Any]],
    year: int | str,
    years: list[int] | None = None,
) -> dict[str, Any]:
    """Write JSON + CSVs to data/cert-in/ and mirror to cert-in/data/."""
    # Sort newest first: date desc, then ID desc
    advisories.sort(key=lambda a: (a.get("date") or "", a.get("id") or ""), reverse=True)

    # Attach per-advisory CVE summary metrics
    total_kev_links = 0
    unique_kev_cves: set[str] = set()
    sev_counts: dict[str, int] = {}
    civn_count = 0
    ciad_count = 0
    warnings_count = 0

    for a in advisories:
        if a["id"].startswith("CIVN-"):
            civn_count += 1
        elif a["id"].startswith("CIAD-"):
            ciad_count += 1
        sev = a.get("severity") or "Unknown"
        sev_counts[sev] = sev_counts.get(sev, 0) + 1
        if a.get("parse_warnings"):
            warnings_count += 1

        kev_cves = [c for c in a["cves"] if (cve_details.get(c) or {}).get("kev")]
        a["kev_cves"] = kev_cves
        a["kev_count"] = len(kev_cves)
        total_kev_links += len(kev_cves)
        unique_kev_cves.update(kev_cves)

        scores = [cve_details[c]["cvss_score"] for c in a["cves"] if c in cve_details and cve_details[c].get("cvss_score") is not None]
        epss_vals = [cve_details[c]["epss"] for c in a["cves"] if c in cve_details and cve_details[c].get("epss") is not None]
        a["max_cvss"] = max(scores) if scores else None
        a["max_epss"] = max(epss_vals) if epss_vals else None

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    stats = {
        "year": year,
        "generated_at_utc": now_utc,
        "total_advisories": len(advisories),
        "civn_count": civn_count,
        "ciad_count": ciad_count,
        "by_severity": sev_counts,
        "unique_cves": len(cve_details),
        "kev_cves": len(unique_kev_cves),
        "advisories_with_kev": sum(1 for a in advisories if a["kev_count"] > 0),
        "advisories_with_warnings": warnings_count,
    }

    if years is not None:
        stats["year"] = max(years)
        stats["years"] = years

    payload = {
        "meta": stats,
        "advisories": advisories,
        "cves": cve_details,
    }

    out_dir = repo_root / "data" / "cert-in"
    mirror_dir = repo_root / "cert-in" / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    mirror_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"advisories-{year}.json"
    adv_csv_path = out_dir / f"advisories-{year}.csv"
    cves_csv_path = out_dir / f"advisories-{year}-cves.csv"

    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))

    adv_cols = [
        "id", "notice_type", "date", "severity", "severity_raw", "title",
        "cve_count", "kev_count", "max_cvss", "max_epss",
        "cves", "kev_cves", "software_affected", "overview",
        "target_audience", "risk_assessment", "impact_assessment",
        "remediation_links", "url",
    ]
    with adv_csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=adv_cols)
        w.writeheader()
        for a in advisories:
            w.writerow({
                "id": a["id"],
                "notice_type": a["notice_type"],
                "date": a["date"],
                "severity": a["severity"],
                "severity_raw": a["severity_raw"],
                "title": a["title"],
                "cve_count": a["cve_count"],
                "kev_count": a["kev_count"],
                "max_cvss": "" if a["max_cvss"] is None else a["max_cvss"],
                "max_epss": "" if a["max_epss"] is None else a["max_epss"],
                "cves": "; ".join(a["cves"]),
                "kev_cves": "; ".join(a["kev_cves"]),
                "software_affected": " | ".join(a["software_affected"]),
                "overview": a["overview"],
                "target_audience": a["target_audience"],
                "risk_assessment": a["risk_assessment"],
                "impact_assessment": a["impact_assessment"],
                "remediation_links": "; ".join(a["remediation_links"]),
                "url": a["url"],
            })

    cve_cols = [
        "advisory_id", "notice_type", "advisory_date", "advisory_severity", "advisory_title",
        "cve_id", "cvss_score", "cvss_version", "cvss_severity", "cvss_source",
        "epss", "epss_percentile", "epss_date",
        "kev", "kev_date_added", "kev_due_date", "kev_ransomware",
        "advisory_url", "cve_org_url", "nvd_url",
    ]
    with cves_csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cve_cols)
        w.writeheader()
        for a in advisories:
            for cid in a["cves"]:
                cd = cve_details.get(cid) or {}
                w.writerow({
                    "advisory_id": a["id"],
                    "notice_type": a["notice_type"],
                    "advisory_date": a["date"],
                    "advisory_severity": a["severity"],
                    "advisory_title": a["title"],
                    "cve_id": cid,
                    "cvss_score": "" if cd.get("cvss_score") is None else cd["cvss_score"],
                    "cvss_version": cd.get("cvss_version", ""),
                    "cvss_severity": cd.get("cvss_severity", ""),
                    "cvss_source": cd.get("cvss_source", ""),
                    "epss": "" if cd.get("epss") is None else cd["epss"],
                    "epss_percentile": "" if cd.get("epss_percentile") is None else cd["epss_percentile"],
                    "epss_date": cd.get("epss_date", ""),
                    "kev": "true" if cd.get("kev") else "false",
                    "kev_date_added": cd.get("kev_date_added", ""),
                    "kev_due_date": cd.get("kev_due_date", ""),
                    "kev_ransomware": cd.get("kev_ransomware", ""),
                    "advisory_url": a["url"],
                    "cve_org_url": cd.get("cve_org_url", f"https://www.cve.org/CVERecord?id={cid}"),
                    "nvd_url": cd.get("nvd_url", f"https://nvd.nist.gov/vuln/detail/{cid}"),
                })

    # Mirror files into cert-in/data/ for GitHub Pages static serving
    for src in (json_path, adv_csv_path, cves_csv_path):
        shutil.copy2(src, mirror_dir / src.name)

    return stats


def main() -> int:
    ap = argparse.ArgumentParser(description="Build 2026 CERT-In advisories dataset")
    ap.add_argument("--year", type=int, default=2026)
    ap.add_argument("--all-years", action="store_true", help="Refresh every year from 2026 through the current year in India")
    ap.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--cache-dir", type=Path, default=Path("/tmp/cert-in-html-cache"))
    ap.add_argument("--delay", type=float, default=0.8, help="Polite delay between CERT-In HTTP requests (seconds)")
    ap.add_argument("--full", action="store_true", help="Scan all list pages instead of stopping at known IDs")
    ap.add_argument("--reparse", action="store_true", help="Re-parse all advisories from cached HTML if present")
    ap.add_argument("--max-nvd-lookups", type=int, default=40, help="Max live single-CVE NVD API 2.0 queries per run")
    args = ap.parse_args()

    repo_root: Path = args.repo_root.resolve()
    data_dir = repo_root / "data" / "cert-in"
    json_path = data_dir / f"advisories-{args.year}.json"
    args.cache_dir.mkdir(parents=True, exist_ok=True)

    # Load existing dataset if present
    existing_advisories: dict[str, dict[str, Any]] = {}
    existing_cves: dict[str, dict[str, Any]] = {}
    years = [args.year]
    load_paths = [json_path]
    if args.all_years:
        india_now = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30)))
        stored_years = [
            int(m.group(1))
            for path in data_dir.glob("advisories-*.json")
            if (m := re.fullmatch(r"advisories-(\d{4})\.json", path.name))
        ]
        combined_path = data_dir / "advisories-all.json"
        if combined_path.is_file():
            combined_prev = json.loads(combined_path.read_text(encoding="utf-8"))
            stored_years.extend(combined_prev.get("meta", {}).get("years", []))
        last_year = max([2026, india_now.year] + stored_years)
        years = list(range(2026, last_year + 1))
        load_paths = [data_dir / f"advisories-{y}.json" for y in years]
        load_paths.append(combined_path)

    for path in load_paths:
        if path.is_file():
            try:
                prev = json.loads(path.read_text(encoding="utf-8"))
                for a in prev.get("advisories", []) or []:
                    existing_advisories[a["id"]] = a
                for cid, details in (prev.get("cves", {}) or {}).items():
                    existing_cves[cid] = details
                print(f"[init] loaded {path.name}: {len(existing_advisories)} existing advisories, {len(existing_cves)} CVEs", file=sys.stderr)
            except Exception as e:
                print(f"[warn] could not read existing {path}: {e}", file=sys.stderr)
                if args.all_years:
                    return 1

    known_ids = set(existing_advisories.keys())
    incremental = bool(known_ids) and not args.full

    # Fetch each CERT-In list independently so one failure does not discard the other.
    incomplete = False
    lists: dict[str, list[dict[str, str]]] = {"civn": [], "ciad": []}
    for year in sorted(years, reverse=True):
        for kind in ("civn", "ciad"):
            try:
                items = scrape_list(kind, year, args.delay, known_ids, incremental)
                if args.all_years:
                    other_years = [it for it in items if it["id"].split("-")[1] != str(year)]
                    if other_years:
                        print(f"[list] ignored {len(other_years)} notices from other years in {kind.upper()} {year} list", file=sys.stderr)
                    items = [it for it in items if it["id"].split("-")[1] == str(year)]
                    print(f"[list] {year} {kind.upper()}: {len(items)} notices", file=sys.stderr)
                if args.all_years and not items:
                    prefix = "CIVN" if kind == "civn" else "CIAD"
                    if any(aid.startswith(f"{prefix}-{year}-") for aid in known_ids):
                        incomplete = True
                        print(f"[warn] CERT-In {kind.upper()} {year} returned no notices; preserving previously collected notices", file=sys.stderr)
                lists[kind].extend(items)
            except Exception as e:
                incomplete = True
                print(f"[warn] CERT-In {kind.upper()} {year} list fetch failed ({e}); preserving existing data for this list", file=sys.stderr)
    civn_stubs = lists["civn"]
    ciad_stubs = lists["ciad"]
    print(f"[list] fetched {len(civn_stubs)} CIVN stubs, {len(ciad_stubs)} CIAD stubs", file=sys.stderr)

    if not civn_stubs and not ciad_stubs:
        print("[warn] CERT-In returned 0 items (possible outage); preserving existing data", file=sys.stderr)
        return 1

    # Merge stubs with existing advisories
    stubs_by_id: dict[str, tuple[dict[str, str], str]] = {}
    for s in civn_stubs:
        stubs_by_id[s["id"]] = (s, "Vulnerability Note")
    for s in ciad_stubs:
        stubs_by_id[s["id"]] = (s, "Advisory")

    # Determine which detail pages need fetching or reparsing
    to_fetch = [
        aid for aid in stubs_by_id
        if (aid not in existing_advisories) or args.reparse
    ]
    print(f"[detail] {len(to_fetch)} detail pages to process", file=sys.stderr)

    fetched_ok = 0
    fetched_err = 0
    rate_lock = threading.Lock()
    last_req_ts = [0.0]

    def fetch_one(aid: str) -> tuple[str, dict[str, Any] | None]:
        stub, notice_type = stubs_by_id[aid]
        cache_file = args.cache_dir / f"{aid}.html"
        if cache_file.is_file() and cache_file.stat().st_size > 1000:
            page_html = cache_file.read_text(encoding="utf-8", errors="replace")
            return aid, parse_detail_html(page_html, stub, notice_type)
        if args.delay > 0:
            with rate_lock:
                now = time.monotonic()
                wait = args.delay - (now - last_req_ts[0])
                if wait > 0:
                    time.sleep(wait)
                last_req_ts[0] = time.monotonic()
        try:
            page_html = http_get(stub["url"], timeout=30, retries=3)
            if "Page Requested Currently Not available" in page_html:
                print(f"[warn] {aid} returned Not Available", file=sys.stderr)
                return aid, None
            cache_file.write_text(page_html, encoding="utf-8")
            return aid, parse_detail_html(page_html, stub, notice_type)
        except Exception as e:
            print(f"[warn] failed fetching {aid}: {e}", file=sys.stderr)
            return aid, None

    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(fetch_one, aid): aid for aid in sorted(to_fetch)}
        for idx, fut in enumerate(as_completed(futs), 1):
            aid, parsed = fut.result()
            if parsed is None:
                fetched_err += 1
            else:
                existing_advisories[aid] = parsed
                fetched_ok += 1
            if idx % 50 == 0 or idx == len(to_fetch):
                print(f"[detail] processed {idx}/{len(to_fetch)} (ok={fetched_ok}, err={fetched_err})", file=sys.stderr)

    if not existing_advisories:
        print("[warn] no advisories parsed; exiting without writing", file=sys.stderr)
        return 1

    # Collect all unique CVEs across all advisories
    all_cves = sorted({c for a in existing_advisories.values() for c in a.get("cves", [])})
    local_6m = load_local_6m_cves(repo_root)
    print(f"[enrich] loaded {len(local_6m)} CVEs from local 6-month CSVs", file=sys.stderr)

    cve_details = enrich_cves(
        all_cves,
        existing_cves,
        local_6m,
        max_nvd_lookups=args.max_nvd_lookups,
    )

    if args.all_years:
        for year in years:
            yearly = [a for a in existing_advisories.values() if a["id"].split("-")[1] == str(year)]
            if yearly:
                yearly_cves = {c for a in yearly for c in a.get("cves", [])}
                write_outputs(
                    repo_root,
                    yearly,
                    {c: cve_details[c] for c in sorted(yearly_cves)},
                    year,
                )
        stats = write_outputs(repo_root, list(existing_advisories.values()), cve_details, "all", years=years)
    else:
        stats = write_outputs(repo_root, list(existing_advisories.values()), cve_details, args.year)
    print(json.dumps(stats, indent=2))
    if incomplete or fetched_err:
        print("[warn] CERT-In refresh incomplete; saved the data that was retrieved", file=sys.stderr)
        # The workflow saves partial results for exit code 3, then reports failure.
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
