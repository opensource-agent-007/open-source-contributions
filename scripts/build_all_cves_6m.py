#!/usr/bin/env python3
"""Build data/all-cves-last-6-months.csv: every CVE record whose CVE-record datePublished falls in the rolling window.

Sources (never guessed; missing values stay blank):
  * CVEProject/cvelistV5 (authoritative list; cve.org record: datePublished, state, CNA data, CNA CVSS)
  * NVD API 2.0 (vulnStatus; NVD-assigned CVSS = metrics of type "Primary")
  * CISA KEV JSON (kev flag, dateAdded)

Usage (weekly refresh, run from the repo root):
  git clone --depth 1 https://github.com/CVEProject/cvelistV5.git /tmp/cvelistV5      # fresh checkout of the CVE list
  python3 scripts/build_all_cves_6m.py --cvelist /tmp/cvelistV5 --workdir /tmp/all-cves-6m-work \
      --end 2026-12-15 --out data/all-cves-last-6-months.csv
NVD is queried unauthenticated (5 requests / 30 s); set NVD_API_KEY to use a key (50 / 30 s).
Cached NVD pages in --workdir make a re-run resumable. Prints a stats JSON used for the README section.
"""
import argparse, csv, datetime as dt, glob, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
COLS = ["cve_id", "date_published", "date_updated", "state", "assigner_cna", "vendor", "product", "title", "description",
        "cwe_ids", "cna_cvss_version", "cna_cvss_score", "cna_severity", "nvd_status", "nvd_cvss_version",
        "nvd_cvss_score", "nvd_severity", "kev", "kev_date_added", "cve_org_url", "nvd_url"]


def norm_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(dt.timezone.utc)


def fmt(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else ""


def clean(s):
    return re.sub(r"\s*[\r\n]+\s*", " ", s or "").strip()


def uniq_join(vals):
    seen, out = set(), []
    for v in vals:
        v = clean(v)
        if v and v not in seen:
            seen.add(v)
            out.append(v)
    return "; ".join(out)


MAX_CELL = 2000  # vendor/product lists can reach >100 KB (Excel cell limit is 32,767); longer lists are cut at a "; " boundary


def cap_cell(v):
    if len(v) <= MAX_CELL:
        return v
    parts, total, kept = v.split("; "), 0, []
    for p in parts:
        if total + len(p) + 2 > MAX_CELL - 40:
            break
        kept.append(p)
        total += len(p) + 2
    return "; ".join(kept) + "; ... (+%d more, see cve_org_url)" % (len(parts) - len(kept))


def cna_cvss(cna):
    """Return (version, score, severity) of the CNA's own CVSS: prefer v4.0, then v3.1, v3.0, v2.0."""
    best = {}
    for m in cna.get("metrics", []) or []:
        for key, ver in (("cvssV4_0", "4.0"), ("cvssV3_1", "3.1"), ("cvssV3_0", "3.0"), ("cvssV2_0", "2.0")):
            c = m.get(key)
            if c and c.get("baseScore") is not None and ver not in best:
                best[ver] = (ver, c["baseScore"], c.get("baseSeverity", "") or "")
    for ver in ("4.0", "3.1", "3.0", "2.0"):
        if ver in best:
            return best[ver]
    return ("", "", "")


def parse_record(path, lo, hi):
    with open(path, encoding="utf-8") as f:
        r = json.load(f)
    md = r.get("cveMetadata", {})
    pub = norm_date(md.get("datePublished"))
    if not pub or not (lo <= pub < hi):
        return None, (md.get("state"), bool(pub))
    cna = (r.get("containers", {}) or {}).get("cna", {}) or {}
    desc = ""
    for d in cna.get("descriptions", []) or []:
        if str(d.get("lang", "")).lower().startswith("en"):
            desc = clean(d.get("value"))
            break
    if not desc and md.get("state") == "REJECTED":
        for d in cna.get("rejectedReasons", []) or []:
            if str(d.get("lang", "")).lower().startswith("en"):
                desc = clean(d.get("value"))
                break
    aff = cna.get("affected", []) or []
    cwes = []
    for pt in cna.get("problemTypes", []) or []:
        for d in pt.get("descriptions", []) or []:
            if d.get("cweId"):
                cwes.append(d["cweId"])
    ver, score, sev = cna_cvss(cna)
    cid = md["cveId"]
    row = {
        "cve_id": cid, "date_published": fmt(pub), "date_updated": fmt(norm_date(md.get("dateUpdated"))),
        "state": md.get("state", ""), "assigner_cna": md.get("assignerShortName", "") or "",
        "vendor": uniq_join(a.get("vendor", "") for a in aff), "product": uniq_join(a.get("product", "") for a in aff),
        "title": clean(cna.get("title")), "description": desc, "cwe_ids": uniq_join(cwes),
        "cna_cvss_version": ver, "cna_cvss_score": score, "cna_severity": sev,
        "nvd_status": "", "nvd_cvss_version": "", "nvd_cvss_score": "", "nvd_severity": "",
        "kev": "", "kev_date_added": "",
        "cve_org_url": "https://www.cve.org/CVERecord?id=" + cid,
        "nvd_url": "https://nvd.nist.gov/vuln/detail/" + cid,
    }
    return row, None


def load_cvelist(root, lo, hi):
    rows, skipped = {}, {}
    n = 0
    for p in glob.iglob(os.path.join(root, "cves", "*", "*", "CVE-*.json")):
        n += 1
        row, sk = parse_record(p, lo, hi)
        if row:
            rows[row["cve_id"]] = row
        elif sk and sk[0] == "REJECTED" and not sk[1]:
            skipped["rejected_without_datePublished"] = skipped.get("rejected_without_datePublished", 0) + 1
    return rows, n, skipped


def http_json(url, headers=None, tries=8, timeout=240):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "osc-all-cves-6m/1.0", **(headers or {})})
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except Exception as e:
            print("retry", t, url[:140], e, file=sys.stderr)
            time.sleep(15 + 15 * t)
    raise SystemExit("failed: " + url)


def nvd_headers():
    k = os.environ.get("NVD_API_KEY")
    return {"apiKey": k} if k else {}


def nvd_pause():
    time.sleep(1.0 if os.environ.get("NVD_API_KEY") else 7.0)


def fetch_nvd(workdir, start, end):
    """All NVD CVEs with NVD-published date in [start, end], 30-day slices, cached per page."""
    out = {}
    cur = start
    while cur < end:
        nxt = min(cur + dt.timedelta(days=30), end)
        i = 0
        while True:
            cache = os.path.join(workdir, "nvd_%s_%d.json" % (cur.strftime("%Y%m%d"), i))
            if os.path.exists(cache):
                d = json.load(open(cache))
            else:
                q = urllib.parse.urlencode({"pubStartDate": cur.strftime("%Y-%m-%dT%H:%M:%S.000"),
                                            "pubEndDate": nxt.strftime("%Y-%m-%dT%H:%M:%S.000"),
                                            "resultsPerPage": 2000, "startIndex": i})
                d = http_json(NVD + "?" + q, nvd_headers())
                json.dump(d, open(cache, "w"))
                nvd_pause()
            for v in d["vulnerabilities"]:
                out[v["cve"]["id"]] = v["cve"]
            print("nvd", cur.date(), i, d["totalResults"], len(out), file=sys.stderr)
            i += 2000
            if i >= d["totalResults"]:
                break
        cur = nxt
    return out


def fetch_nvd_single(workdir, cid):
    cache = os.path.join(workdir, "nvd_single_%s.json" % cid)
    if os.path.exists(cache):
        d = json.load(open(cache))
    else:
        d = http_json(NVD + "?cveId=" + cid, nvd_headers())
        json.dump(d, open(cache, "w"))
        nvd_pause()
    v = d.get("vulnerabilities") or []
    return v[0]["cve"] if v else None


def nvd_score(cve):
    """NVD-assigned score = metric of type Primary; prefer v4.0, then v3.1, then v3.0. Secondary (CNA-supplied) scores are not used."""
    m = cve.get("metrics", {}) or {}
    for key in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30"):
        prim = [x for x in m.get(key, []) or [] if x.get("type") == "Primary"]
        if prim:
            prim.sort(key=lambda x: 0 if x.get("source") == "nvd@nist.gov" else 1)
            c = prim[0]["cvssData"]
            sev = c.get("baseSeverity") or prim[0].get("baseSeverity") or ""
            return c.get("version", ""), c.get("baseScore", ""), sev
    return "", "", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cvelist", required=True)
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--end", required=True, help="last included UTC date, YYYY-MM-DD")
    ap.add_argument("--start", help="first included UTC date (default: end minus 183 days)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-nvd", action="store_true")
    ap.add_argument("--max-mb", type=float, default=50.0, help="split into monthly files when the single CSV is larger than this")
    a = ap.parse_args()
    os.makedirs(a.workdir, exist_ok=True)
    end_d = dt.date.fromisoformat(a.end)
    start_d = dt.date.fromisoformat(a.start) if a.start else end_d - dt.timedelta(days=183)
    lo = dt.datetime.combine(start_d, dt.time(), dt.timezone.utc)
    hi = dt.datetime.combine(end_d + dt.timedelta(days=1), dt.time(), dt.timezone.utc)

    rows_p = os.path.join(a.workdir, "rows.json")
    if os.path.exists(rows_p):
        rows, n, skipped = json.load(open(rows_p))
    else:
        rows, n, skipped = load_cvelist(a.cvelist, lo, hi)
        json.dump([rows, n, skipped], open(rows_p, "w"))
    print("cvelist records scanned:", n, "in window:", len(rows), file=sys.stderr)

    kev_p = os.path.join(a.workdir, "kev.json")
    if not os.path.exists(kev_p):
        json.dump(http_json(KEV_URL), open(kev_p, "w"))
    kev = {v["cveID"]: v["dateAdded"] for v in json.load(open(kev_p))["vulnerabilities"]}
    for cid, r in rows.items():
        if cid in kev:
            r["kev"], r["kev_date_added"] = "yes", kev[cid]

    nvd = {}
    nvd_single_missing = 0
    if not a.no_nvd:
        nvd = fetch_nvd(a.workdir, lo - dt.timedelta(days=1), dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=1))
        for cid in sorted(set(rows) - set(nvd)):
            c = fetch_nvd_single(a.workdir, cid)
            if c:
                nvd[cid] = c
            else:
                nvd_single_missing += 1
        for cid, r in rows.items():
            c = nvd.get(cid)
            if not c:
                continue
            r["nvd_status"] = c.get("vulnStatus", "")
            r["nvd_cvss_version"], r["nvd_cvss_score"], r["nvd_severity"] = nvd_score(c)

    nvd_secondary_only = sum(1 for cid, r in rows.items() if cid in nvd and r["nvd_cvss_score"] == "" and
                             any(x.get("type") == "Secondary" for k in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30")
                                 for x in (nvd[cid].get("metrics", {}) or {}).get(k, []) or []))

    def key(r):
        y, nn = r["cve_id"].split("-")[1:]
        return (r["date_published"], int(y), int(nn))

    out_rows = sorted(rows.values(), key=key, reverse=True)
    capped = 0
    for r in out_rows:
        for c in ("vendor", "product"):
            nv_ = cap_cell(r[c])
            if nv_ != r[c]:
                capped += 1
                r[c] = nv_
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    split_dir = a.out[:-4]  # data/all-cves-last-6-months.csv -> data/all-cves-last-6-months/YYYY-MM.csv

    def write_csv(path, rs):
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
            w.writeheader()
            w.writerows(rs)

    write_csv(a.out, out_rows)
    single_bytes = os.path.getsize(a.out)
    out_files = [a.out]
    if single_bytes > a.max_mb * 1024 * 1024:
        os.remove(a.out)
        os.makedirs(split_dir, exist_ok=True)
        for old in glob.glob(os.path.join(split_dir, "*.csv")):
            os.remove(old)
        by_month = {}
        for r in out_rows:
            by_month.setdefault(r["date_published"][:7], []).append(r)
        out_files = []
        for mth in sorted(by_month):
            pth = os.path.join(split_dir, mth + ".csv")
            write_csv(pth, by_month[mth])
            out_files.append(pth)
    else:
        if os.path.isdir(split_dir):
            for old in glob.glob(os.path.join(split_dir, "*.csv")):
                os.remove(old)

    from collections import Counter
    stats = {
        "window_start_utc": fmt(lo), "window_end_utc_exclusive": fmt(hi),
        "total": len(out_rows), "records_scanned": n, "skipped": skipped,
        "by_state": Counter(r["state"] for r in out_rows),
        "by_cna_severity": Counter(r["cna_severity"] or "(blank)" for r in out_rows),
        "by_nvd_severity": Counter(r["nvd_severity"] or "(blank)" for r in out_rows),
        "by_nvd_status": Counter(r["nvd_status"] or "(no NVD record)" for r in out_rows),
        "kev": sum(1 for r in out_rows if r["kev"]),
        "with_cna_score": sum(1 for r in out_rows if r["cna_cvss_score"] != ""),
        "with_nvd_record": sum(1 for r in out_rows if r["nvd_status"]),
        "with_nvd_score": sum(1 for r in out_rows if r["nvd_cvss_score"] != ""),
        "without_nvd_record": sum(1 for r in out_rows if not r["nvd_status"]),
        "nvd_single_lookup_not_found": nvd_single_missing,
        "single_file_bytes": single_bytes, "output_files": {p_: os.path.getsize(p_) for p_ in out_files},
        "vendor_or_product_cells_capped": capped, "nvd_cvss_primary_counts_by_version": Counter(r["nvd_cvss_version"] for r in out_rows if r["nvd_cvss_score"] != ""),
        "cvelist_commit": subprocess.run(["git", "-C", a.cvelist, "log", "-1", "--format=%H %cI"], capture_output=True, text=True).stdout.strip(),
        "kev_catalog": {k: json.load(open(kev_p)).get(k) for k in ("catalogVersion", "dateReleased", "count")},
        "nvd_secondary_cna_score_only_not_used": nvd_secondary_only,
        "newest_published": out_rows[0]["date_published"] if out_rows else "",
        "oldest_published": out_rows[-1]["date_published"] if out_rows else "",
    }
    json.dump(stats, open(os.path.join(a.workdir, "stats.json"), "w"), indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
