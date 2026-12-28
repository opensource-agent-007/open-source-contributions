(function () {
  "use strict";

  const root = document.getElementById("ci-app");
  if (!root) return;

  const JSON_URL = root.dataset.jsonUrl;
  const elListView = document.getElementById("ci-list-view");
  const elDetailView = document.getElementById("ci-detail-view");
  const elResults = document.getElementById("ci-results");
  const elPagination = document.getElementById("ci-pagination");
  const elCount = document.getElementById("ci-count");
  const elLastUpdated = document.getElementById("ci-last-updated");

  const fSearch = document.getElementById("f-search");
  const fVendor = document.getElementById("f-vendor");
  const fType = document.getElementById("f-type");
  const fSeverity = document.getElementById("f-severity");
  const fYear = document.getElementById("f-year");
  const fKev = document.getElementById("f-kev");
  const fDateFrom = document.getElementById("f-date-from");
  const fDateTo = document.getElementById("f-date-to");
  const fPerPage = document.getElementById("f-per-page");
  const fClear = document.getElementById("f-clear");

  let dataset = null;
  let advisories = [];
  let byId = new Map();
  let cvesMap = {};
  let filtered = [];
  let currentPage = 1;

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function sevClass(sev) {
    const s = (sev || "Unknown").toLowerCase();
    if (s === "critical") return "ci-sev-critical";
    if (s === "high") return "ci-sev-high";
    if (s === "medium") return "ci-sev-medium";
    if (s === "low") return "ci-sev-low";
    if (s === "informational") return "ci-sev-informational";
    return "ci-sev-unknown";
  }

  function sevLabel(adv) {
    if (!adv.severity_raw && (!adv.severity || adv.severity === "Unknown")) return "Not stated";
    return adv.severity || adv.severity_raw || "Not stated";
  }

  function fmtPct(val) {
    if (val == null || isNaN(val)) return "Not stated";
    return (Number(val) * 100).toFixed(2) + "%";
  }

  function fmtOrdinalPct(val) {
    if (val == null || isNaN(val)) return "Not stated";
    return (Number(val) * 100).toFixed(1) + "th pct";
  }

  function fmtUpdated(iso) {
    if (!iso) return "Not stated";
    try {
      const d = new Date(iso);
      const utc = iso.replace("T", " ").replace("Z", " UTC");
      const local = d.toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" });
      return utc + " (" + local + " local)";
    } catch (_) {
      return iso;
    }
  }

  function getSelectedIdFromUrl() {
    const params = new URLSearchParams(window.location.search);
    const qid = params.get("id");
    if (qid) return qid.trim().toUpperCase();
    const hash = (window.location.hash || "").replace(/^#/, "").trim();
    if (/^(CIVN|CIAD)-\d{4}-\d+$/i.test(hash)) return hash.toUpperCase();
    return null;
  }

  function setUrlId(id) {
    const url = new URL(window.location.href);
    if (id) {
      url.searchParams.set("id", id);
      url.hash = "";
    } else {
      url.searchParams.delete("id");
      url.hash = "";
    }
    window.history.pushState({ id: id || null }, "", url.toString());
  }

  function renderStats(meta) {
    document.getElementById("stat-total").textContent = String(meta.total_advisories || 0);
    document.getElementById("stat-split").textContent = (meta.civn_count || 0) + " / " + (meta.ciad_count || 0);
    const sev = meta.by_severity || {};
    document.getElementById("stat-critical").textContent = String(sev.Critical || 0);
    document.getElementById("stat-high").textContent = String(sev.High || 0);
    document.getElementById("stat-kev").textContent = String(meta.advisories_with_kev || 0);
    document.getElementById("stat-cves").textContent = String(meta.unique_cves || 0);
    elLastUpdated.textContent = fmtUpdated(meta.generated_at_utc);
  }

  function applyFilters(resetPage) {
    if (resetPage) currentPage = 1;
    const q = fSearch.value.trim().toLowerCase();
    const vendor = fVendor.value.trim().toLowerCase();
    const ntype = fType.value;
    const sev = fSeverity.value;
    const yr = fYear.value;
    const kev = fKev.value;
    const dFrom = fDateFrom.value;
    const dTo = fDateTo.value;

    filtered = advisories.filter(function (a) {
      if (ntype && a.notice_type !== ntype) return false;
      if (sev && (a.severity || "Unknown") !== sev) return false;
      if (yr && String(a.year) !== yr) return false;
      if (kev === "kev" && !(a.kev_count > 0)) return false;
      if (kev === "not_kev" && a.kev_count > 0) return false;
      if (dFrom && (!a.date || a.date < dFrom)) return false;
      if (dTo && (!a.date || a.date > dTo)) return false;
      if (vendor && !(a.title || "").toLowerCase().includes(vendor)) return false;
      if (q) {
        const hay = a._search;
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    renderList();
  }

  function renderList() {
    const perPage = parseInt(fPerPage.value, 10) || 25;
    const total = filtered.length;
    const totalPages = Math.max(1, Math.ceil(total / perPage));
    if (currentPage > totalPages) currentPage = totalPages;

    const start = (currentPage - 1) * perPage;
    const end = Math.min(total, start + perPage);
    const slice = filtered.slice(start, end);

    if (total === 0) {
      elCount.textContent = "0 advisories match your filters";
      elResults.innerHTML = '<div class="ci-empty">No advisories match the current filters. Try clearing one or more filters.</div>';
      elPagination.innerHTML = "";
      return;
    }

    elCount.textContent = "Showing " + (start + 1) + "–" + end + " of " + total + " advisories (newest first)";

    elResults.innerHTML = slice.map(function (a) {
      const cveLabel = a.cve_count === 1 ? "1 CVE" : (a.cve_count + " CVEs");
      const kevBadge = a.kev_count > 0
        ? '<span class="ci-badge ci-kev-badge">' + a.kev_count + ' known exploited</span>'
        : "";
      const cvssBadge = a.max_cvss != null
        ? '<span class="ci-badge ci-cvss-pill">Max CVSS ' + esc(Number(a.max_cvss).toFixed(1)) + '</span>'
        : "";
      return (
        '<article class="ci-card" data-id="' + esc(a.id) + '" tabindex="0" role="button" aria-label="Open ' + esc(a.id) + '">' +
          '<div class="ci-card-top">' +
            '<a class="ci-id" href="?id=' + encodeURIComponent(a.id) + '" data-open-id="' + esc(a.id) + '">' + esc(a.id) + '</a>' +
            '<span class="ci-date">' + esc(a.date || a.date_raw || "Not stated") + '</span>' +
            '<span class="ci-badge ' + sevClass(a.severity) + '">' + esc(sevLabel(a)) + '</span>' +
            '<span class="ci-badge ci-type-pill">' + esc(a.notice_type) + '</span>' +
          '</div>' +
          '<div class="ci-title">' + esc(a.title || "Untitled notice") + '</div>' +
          '<div class="ci-card-meta">' +
            '<span class="ci-badge ci-cve-pill">' + esc(cveLabel) + '</span>' +
            kevBadge +
            cvssBadge +
          '</div>' +
        '</article>'
      );
    }).join("");

    renderPagination(totalPages);
  }

  function renderPagination(totalPages) {
    if (totalPages <= 1) {
      elPagination.innerHTML = "";
      return;
    }
    const btns = [];
    btns.push('<button type="button" data-page="' + (currentPage - 1) + '"' + (currentPage <= 1 ? " disabled" : "") + '>← Prev</button>');

    const pages = new Set([1, totalPages, currentPage, currentPage - 1, currentPage + 1, currentPage - 2, currentPage + 2]);
    const sorted = Array.from(pages).filter(function (p) { return p >= 1 && p <= totalPages; }).sort(function (a, b) { return a - b; });
    let prev = 0;
    for (const p of sorted) {
      if (prev && p - prev > 1) btns.push('<span class="ci-muted">…</span>');
      btns.push('<button type="button" data-page="' + p + '"' + (p === currentPage ? ' class="active"' : '') + '>' + p + '</button>');
      prev = p;
    }

    btns.push('<button type="button" data-page="' + (currentPage + 1) + '"' + (currentPage >= totalPages ? " disabled" : "") + '>Next →</button>');
    elPagination.innerHTML = btns.join("");
  }

  function openDetail(id, pushState) {
    const adv = byId.get(id);
    if (!adv) {
      showList(false);
      return;
    }
    if (pushState) setUrlId(id);

    elListView.hidden = true;
    elDetailView.hidden = false;

    const softHtml = (adv.software_affected && adv.software_affected.length)
      ? '<ul class="ci-soft-list">' + adv.software_affected.map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") + "</ul>"
      : '<p class="ci-muted">Not stated</p>';

    const linksHtml = (adv.remediation_links && adv.remediation_links.length)
      ? '<ul class="ci-link-list">' + adv.remediation_links.map(function (u) {
          return '<li><a href="' + esc(u) + '" target="_blank" rel="noopener">' + esc(u) + "</a></li>";
        }).join("") + "</ul>"
      : '<p class="ci-muted">Not stated</p>';

    // Sort CVEs: KEV first, then CVSS desc, then ID
    const sortedCves = (adv.cves || []).slice().sort(function (a, b) {
      const ca = cvesMap[a] || {};
      const cb = cvesMap[b] || {};
      if (Boolean(ca.kev) !== Boolean(cb.kev)) return ca.kev ? -1 : 1;
      const sa = ca.cvss_score == null ? -1 : Number(ca.cvss_score);
      const sb = cb.cvss_score == null ? -1 : Number(cb.cvss_score);
      if (sa !== sb) return sb - sa;
      return a.localeCompare(b);
    });

    const firstVendorLink = (adv.remediation_links && adv.remediation_links.length) ? adv.remediation_links[0] : "";

    let cvesHtml = '<p class="ci-muted">No CVE IDs listed in this CERT-In notice.</p>';
    if (sortedCves.length > 0) {
      const rows = sortedCves.map(function (cid) {
        const cd = cvesMap[cid] || {};
        const cvssText = cd.cvss_score != null
          ? '<strong>' + esc(Number(cd.cvss_score).toFixed(1)) + '</strong>' +
            (cd.cvss_version ? ' <span class="ci-muted">v' + esc(cd.cvss_version) + '</span>' : '') +
            (cd.cvss_source ? '<span class="ci-src-tag">' + esc(cd.cvss_source) + '</span>' : '')
          : '<span class="ci-muted">Not stated</span>';

        const epssText = cd.epss != null
          ? '<strong>' + esc(fmtPct(cd.epss)) + '</strong><br><span class="ci-muted">' + esc(fmtOrdinalPct(cd.epss_percentile)) + '</span>'
          : '<span class="ci-muted">Not stated</span>';

        const kevText = cd.kev
          ? '<span class="ci-badge ci-kev-badge">Known Exploited</span>' +
            (cd.kev_date_added ? '<br><span class="ci-muted">Added ' + esc(cd.kev_date_added) + '</span>' : '')
          : '<span class="ci-muted">Not listed</span>';

        const links = [
          '<a href="' + esc(cd.cve_org_url || ("https://www.cve.org/CVERecord?id=" + cid)) + '" target="_blank" rel="noopener">CVE.org ↗</a>',
          '<a href="' + esc(cd.nvd_url || ("https://nvd.nist.gov/vuln/detail/" + cid)) + '" target="_blank" rel="noopener">NVD ↗</a>',
        ];
        if (firstVendorLink) {
          links.push('<a href="' + esc(firstVendorLink) + '" target="_blank" rel="noopener">Vendor advisory ↗</a>');
        }

        return (
          '<tr>' +
            '<td><code>' + esc(cid) + '</code></td>' +
            '<td>' + cvssText + '</td>' +
            '<td>' + epssText + '</td>' +
            '<td>' + kevText + '</td>' +
            '<td><div class="ci-cve-links">' + links.join(" · ") + '</div></td>' +
          '</tr>'
        );
      }).join("");

      cvesHtml =
        '<div class="ci-cve-table-wrap"><table class="ci-cve-table">' +
          '<thead><tr><th>CVE</th><th>CVSS</th><th>EPSS (30-day / pct)</th><th>CISA KEV</th><th>Links</th></tr></thead>' +
          '<tbody>' + rows + '</tbody>' +
        '</table></div>';
    }

    const kevHeaderBadge = adv.kev_count > 0
      ? '<span class="ci-badge ci-kev-badge">' + adv.kev_count + ' known exploited (KEV)</span>'
      : "";

    elDetailView.innerHTML =
      '<div class="ci-detail-nav">' +
        '<button type="button" class="ci-btn ci-btn-ghost" id="ci-back-btn">← Back to all advisories</button>' +
        '<a class="ci-btn ci-btn-primary" href="' + esc(adv.url) + '" target="_blank" rel="noopener">Official CERT-In notice ↗</a>' +
      '</div>' +

      '<div class="ci-detail-header">' +
        '<div class="ci-card-top">' +
          '<span class="ci-id">' + esc(adv.id) + '</span>' +
          '<span class="ci-date">Published ' + esc(adv.date || adv.date_raw || "Not stated") + '</span>' +
          '<span class="ci-badge ' + sevClass(adv.severity) + '">' + esc(sevLabel(adv)) + '</span>' +
          '<span class="ci-badge ci-type-pill">' + esc(adv.notice_type) + '</span>' +
          kevHeaderBadge +
        '</div>' +
        '<h2>' + esc(adv.title || "Untitled notice") + '</h2>' +
      '</div>' +

      '<div class="ci-detail-section">' +
        '<h3>Affected software</h3>' +
        softHtml +
      '</div>' +

      '<div class="ci-detail-section">' +
        '<h3>Overview</h3>' +
        (adv.overview ? '<p>' + esc(adv.overview) + '</p>' : '<p class="ci-muted">Not stated</p>') +
        '<div class="ci-kv-grid">' +
          '<div class="ci-kv-box"><h4>Target audience</h4><p>' + (adv.target_audience ? esc(adv.target_audience) : '<span class="ci-muted">Not stated</span>') + '</p></div>' +
          '<div class="ci-kv-box"><h4>Risk assessment</h4><p>' + (adv.risk_assessment ? esc(adv.risk_assessment) : '<span class="ci-muted">Not stated</span>') + '</p></div>' +
          '<div class="ci-kv-box"><h4>Impact assessment</h4><p>' + (adv.impact_assessment ? esc(adv.impact_assessment) : '<span class="ci-muted">Not stated</span>') + '</p></div>' +
        '</div>' +
      '</div>' +

      '<div class="ci-detail-section">' +
        '<h3>Description</h3>' +
        (adv.description ? '<div class="ci-pre-text">' + esc(adv.description) + '</div>' : '<p class="ci-muted">Not stated</p>') +
      '</div>' +

      '<div class="ci-detail-section">' +
        '<h3>Remediation &amp; vendor links</h3>' +
        (adv.solution ? '<div class="ci-pre-text">' + esc(adv.solution) + '</div>' : '') +
        linksHtml +
      '</div>' +

      '<div class="ci-detail-section">' +
        '<h3>CVEs (' + sortedCves.length + ')</h3>' +
        cvesHtml +
        (adv.cve_note ? '<p class="ci-muted" style="margin-top:.5rem">' + esc(adv.cve_note) + '</p>' : '') +
      '</div>';

    document.getElementById("ci-back-btn").addEventListener("click", function () {
      showList(true);
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function showList(pushState) {
    if (pushState) setUrlId(null);
    elDetailView.hidden = true;
    elListView.hidden = false;
  }

  // Event wiring
  [fSearch, fVendor, fType, fSeverity, fYear, fKev, fDateFrom, fDateTo, fPerPage].forEach(function (el) {
    el.addEventListener("input", function () { applyFilters(true); });
    el.addEventListener("change", function () { applyFilters(true); });
  });

  fClear.addEventListener("click", function () {
    fSearch.value = "";
    fVendor.value = "";
    fType.value = "";
    fSeverity.value = "";
    fYear.value = "";
    fKev.value = "";
    fDateFrom.value = "";
    fDateTo.value = "";
    applyFilters(true);
  });

  elResults.addEventListener("click", function (ev) {
    const link = ev.target.closest("[data-open-id]");
    if (link) {
      ev.preventDefault();
      openDetail(link.dataset.openId, true);
      return;
    }
    const card = ev.target.closest(".ci-card");
    if (card && card.dataset.id) {
      openDetail(card.dataset.id, true);
    }
  });

  elResults.addEventListener("keydown", function (ev) {
    if (ev.key === "Enter" || ev.key === " ") {
      const card = ev.target.closest(".ci-card");
      if (card && card.dataset.id) {
        ev.preventDefault();
        openDetail(card.dataset.id, true);
      }
    }
  });

  elPagination.addEventListener("click", function (ev) {
    const btn = ev.target.closest("button[data-page]");
    if (!btn || btn.disabled) return;
    currentPage = parseInt(btn.dataset.page, 10) || 1;
    renderList();
    elListView.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  window.addEventListener("popstate", function () {
    const id = getSelectedIdFromUrl();
    if (id && byId.has(id)) {
      openDetail(id, false);
    } else {
      showList(false);
    }
  });

  // Load dataset
  fetch(JSON_URL)
    .then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    })
    .then(function (data) {
      dataset = data;
      advisories = data.advisories || [];
      cvesMap = data.cves || {};

      // Populate year dropdown dynamically
      const years = Array.from(new Set(advisories.map(function (a) { return String(a.year); }))).sort().reverse();
      fYear.innerHTML = '<option value="">All years</option>' + years.map(function (y) {
        return '<option value="' + esc(y) + '">' + esc(y) + '</option>';
      }).join("");

      for (const a of advisories) {
        a._search = [
          a.id,
          a.title,
          a.vendor_info,
          (a.software_affected || []).join(" "),
          a.overview,
          a.description,
          (a.cves || []).join(" "),
        ].join(" ").toLowerCase();
        byId.set(a.id, a);
      }

      renderStats(data.meta || {});
      applyFilters(true);

      const initialId = getSelectedIdFromUrl();
      if (initialId && byId.has(initialId)) {
        openDetail(initialId, false);
      }
    })
    .catch(function (err) {
      elCount.textContent = "Failed to load CERT-In dataset";
      elResults.innerHTML = '<div class="ci-empty">Could not load <code>' + esc(JSON_URL) + '</code>: ' + esc(err.message) + '</div>';
    });
})();
