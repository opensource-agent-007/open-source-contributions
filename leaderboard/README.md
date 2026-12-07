# CVE researcher leaderboard (partial) — last 90 days

> **Data window:** CVEs published 2026-09-09 → 2026-12-08 · **Generated:** 2026-12-08
> **Methodology:** NVD CVE API 2.0 queried for CVEs in the window with CVSS v3 CRITICAL severity (279 records; v4-CRITICAL query returned none extra). Ranked by NVD CVSS base score (v4.0 if present, else v3.1/3.0; Primary score preferred), tie-break CISA KEV listing, then reference count, then recency. Cross-referenced with 2663 GitHub-reviewed advisories in the same window for GHSA IDs and researcher credits. CVSS scores, KEV flags and counts come from the cited sources (NVD, CISA KEV, GitHub Advisory Database) and are not independently scored.

> **Scope — partial leaderboard:** counts only GitHub-reviewed advisories published in the window that credit a GitHub user as **finder / reporter / analyst** (maintainer, coordinator and remediation credits excluded). NVD and most vendor CNAs do not publish per-researcher credit, so researchers credited elsewhere are missing. 1217 credited handles found; top 50 shown.
> **Profile links:** GitHub profile from the advisory credit; name, website and X are only what each person self-lists on their public GitHub profile. LinkedIn shown only when that self-listed website is a LinkedIn URL. No other links were searched for or inferred.
> **Movement:** “Move” compares rank with the previous version (window 2026-09-02 → 2026-12-01, generated 2026-12-01); “Δ adv.” is the change in credited-advisory count. Windows differ by 7 days, so changes reflect advisories entering and leaving the window.

> **Also in this refresh:** [Newly listed CVEs](new-cves.md) — independent of researcher credit. The newest section (week of 2026-12-08, window 2026-12-02 → 2026-12-08) lists CVEs added to the [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) plus Critical CVEs **published** with an NVD CVSS base score of 9.8 or higher, with a plain-language summary, impact, sourced patch/fixed version, and update steps. Older sections are kept unchanged below it. Facts are linked to NVD, [cve.org](https://www.cve.org/), GitHub advisories, CISA KEV, OSV, and vendor advisories.

> **Industries most impacted (added 2026-12-07; refreshed 2026-12-08).** Top 250 CVEs ([table](../cve-list/README.md)): 3 of 250 have a sourced industry (3 of 13 KEV); 247 are “not stated in sources”. Most named: Energy (3, KEV 3), Communications (2, KEV 2), Critical Manufacturing (2, KEV 2), Education (2, KEV 2), Information Technology (2, KEV 2), Associations and non-profits (1, KEV 1). Newly listed CVEs ([new-cves.md](new-cves.md)): 8 of 78 have a sourced industry (8 of 44 KEV); 70 are “not stated in sources”. Most named: Commercial Facilities (3, KEV 3), Airlines and travel (1, KEV 1), Communications (1, KEV 1), Education (1, KEV 1), Energy (1, KEV 1), Financial Services (1, KEV 1). This week’s new section (2026-12-02 → 2026-12-08): 1 of 7 rows has a sourced industry — Energy (victim sector, CVE-2026-139934, Azure API Management; Norway’s NSM via CIS). Full per-industry tables and per-CVE sources are in those two files; counts are mentions by a linked source, not severity.

| # | Move | Researcher | Name (GitHub profile) | Credited advisories | Δ adv. | With CVE | Website | X | LinkedIn |
|---|---|---|---|---|---|---|---|---|---|
| 1 | — | [@manus-use](https://github.com/manus-use) | Jace | [94](https://github.com/advisories?query=credit%3Amanus-use) | +5 | 83 |  |  |  |
| 2 | ▲ 1 | [@manus-pi](https://github.com/manus-pi) | Daniel Coles | [63](https://github.com/advisories?query=credit%3Amanus-pi) | +12 | 57 |  |  |  |
| 3 | ▼ 1 | [@arpitjain099](https://github.com/arpitjain099) | Arpit Jain | [50](https://github.com/advisories?query=credit%3Aarpitjain099) | -3 | 48 |  |  |  |
| 4 | ▲ 1 | [@EQSTLab](https://github.com/EQSTLab) | EQSTLab | [32](https://github.com/advisories?query=credit%3AEQSTLab) | -2 | 27 |  | https://x.com/EQSTLab |  |
| 5 | ▲ 4 | [@rexpository](https://github.com/rexpository) | Rex Liu | [23](https://github.com/advisories?query=credit%3Arexpository) | -5 | 23 | https://rexliu.com | https://x.com/rex_liu |  |
| 6 | ▲ 2 | [@sondt99](https://github.com/sondt99) | Thai Son Dinh | [21](https://github.com/advisories?query=credit%3Asondt99) | -7 | 18 | https://nosiaht.com | https://x.com/_sondt_ |  |
| 7 | ▲ 9 | [@rossabaker](https://github.com/rossabaker) | Ross A. Baker | [17](https://github.com/advisories?query=credit%3Arossabaker) | +3 | 17 | https://rossabaker.com/ |  |  |
| 8 | ▼ 2 | [@Gal3m](https://github.com/Gal3m) | Ali Sadeghi | [17](https://github.com/advisories?query=credit%3AGal3m) | -15 | 16 |  | https://x.com/Gal3m |  |
| 9 | ▲ 1 | [@zuhairhalawa](https://github.com/zuhairhalawa) | Zuhair Halawa | [17](https://github.com/advisories?query=credit%3Azuhairhalawa) | -1 | 14 | https://zuhairhalawa.com |  |  |
| 10 | ▲ 1 | [@MegaManSec](https://github.com/MegaManSec) | Joshua Rogers | [16](https://github.com/advisories?query=credit%3AMegaManSec) | ±0 | 16 | https://joshua.hu/ |  |  |
| 11 | ▲ 1 | [@tonghuaroot](https://github.com/tonghuaroot) | tonghuaroot (童话) | [15](https://github.com/advisories?query=credit%3Atonghuaroot) | ±0 | 13 | https://www.tonghuaroot.com |  |  |
| 12 | ▲ 1 | [@stefan6419846](https://github.com/stefan6419846) | Stefan | [15](https://github.com/advisories?query=credit%3Astefan6419846) | ±0 | 15 |  |  |  |
| 13 | ▼ 6 | [@mrostamipoor](https://github.com/mrostamipoor) | Maryam Rostamipoor | [14](https://github.com/advisories?query=credit%3Amrostamipoor) | -15 | 14 | https://mrostamipoor.github.io/ | https://x.com/MRostamipoor |  |
| 14 | ▲ 1 | [@alham-rizvi](https://github.com/alham-rizvi) | Alham Rizvi | [14](https://github.com/advisories?query=credit%3Aalham-rizvi) | ±0 | 13 | https://alhamrizvi.in |  |  |
| 15 | 🆕 new | [@gistrec](https://github.com/gistrec) | Aleksandr Kovalko | [13](https://github.com/advisories?query=credit%3Agistrec) | new | 13 |  |  |  |
| 16 | ▼ 2 | [@DavidCarliez](https://github.com/DavidCarliez) | David Carliez | [13](https://github.com/advisories?query=credit%3ADavidCarliez) | -1 | 12 |  |  |  |
| 17 | ▲ 6 | [@koyokr](https://github.com/koyokr) | Younghun Ko | [12](https://github.com/advisories?query=credit%3Akoyokr) | +2 | 11 | https://koyo.kr | https://x.com/koyo___ |  |
| 18 | ▲ 19 | [@eros938](https://github.com/eros938) | Khizar Ali Shah | [12](https://github.com/advisories?query=credit%3Aeros938) | +4 | 12 | https://eros-98.vercel.app |  |  |
| 19 | ▲ 19 | [@hash3liZer](https://github.com/hash3liZer) | Shameer Kashif (Shiri) | [12](https://github.com/advisories?query=credit%3Ahash3liZer) | +4 | 12 | https://shameerkashif.me |  |  |
| 20 | ▲ 5 | [@arkmarta](https://github.com/arkmarta) | Arkadiusz Marta | [12](https://github.com/advisories?query=credit%3Aarkmarta) | +2 | 10 | https://resource.re |  |  |
| 21 | ▼ 1 | [@de3erve-hunter](https://github.com/de3erve-hunter) |  | [12](https://github.com/advisories?query=credit%3Ade3erve-hunter) | ±0 | 12 |  |  |  |
| 22 | ▼ 4 | [@iaohkut-from-NightWolf-Team](https://github.com/iaohkut-from-NightWolf-Team) | iaohkut | [11](https://github.com/advisories?query=credit%3Aiaohkut-from-NightWolf-Team) | -2 | 8 |  |  |  |
| 23 | ▼ 2 | [@NotAFlightRisk](https://github.com/NotAFlightRisk) | Peng | [11](https://github.com/advisories?query=credit%3ANotAFlightRisk) | -1 | 9 | https://peng.ly |  |  |
| 24 | ▼ 2 | [@euriconicacio](https://github.com/euriconicacio) | Eurico Nicacio | [11](https://github.com/advisories?query=credit%3Aeuriconicacio) | ±0 | 10 | https://euriconicacio.github.io/ |  |  |
| 25 | ▼ 6 | [@fg0x0](https://github.com/fg0x0) | fg0x0 | [11](https://github.com/advisories?query=credit%3Afg0x0) | -2 | 11 | https://youtube.com/fantasm |  |  |
| 26 | ▼ 22 | [@Shirshakhtml](https://github.com/Shirshakhtml) | Shirshak Roy | [11](https://github.com/advisories?query=credit%3AShirshakhtml) | -28 | 9 |  |  |  |
| 27 | 🆕 new | [@sporkmonger](https://github.com/sporkmonger) | Bob Aman | [10](https://github.com/advisories?query=credit%3Asporkmonger) | new | 10 | http://sporkmonger.com/ |  |  |
| 28 | ▼ 11 | [@Pig-Tail](https://github.com/Pig-Tail) | Thepigtails | [10](https://github.com/advisories?query=credit%3APig-Tail) | -3 | 10 |  | https://x.com/jgonzalezmilla |  |
| 29 | ▼ 5 | [@iam-niranjan](https://github.com/iam-niranjan) | Niranjan Ganesan | [10](https://github.com/advisories?query=credit%3Aiam-niranjan) | ±0 | 10 | https://securityinsights.io/ |  |  |
| 30 | ▼ 4 | [@JellowBeanz26](https://github.com/JellowBeanz26) |  | [10](https://github.com/advisories?query=credit%3AJellowBeanz26) | ±0 | 6 |  |  |  |
| 31 | ▼ 4 | [@dinhvaren](https://github.com/dinhvaren) | Lương Nguyễn Ngọc Đình | [10](https://github.com/advisories?query=credit%3Adinhvaren) | ±0 | 10 | https://dinhvaren.io.vn |  |  |
| 32 | 🆕 new | [@samuel871211](https://github.com/samuel871211) | 陳昱昇（YuSheng Chen） | [9](https://github.com/advisories?query=credit%3Asamuel871211) | new | 9 | https://hackerone.com/yushengchen |  |  |
| 33 | ▼ 4 | [@Str1ckl4nd](https://github.com/Str1ckl4nd) | Strickland | [9](https://github.com/advisories?query=credit%3AStr1ckl4nd) | ±0 | 9 |  |  |  |
| 34 | ▼ 6 | [@HDWSec](https://github.com/HDWSec) |  | [9](https://github.com/advisories?query=credit%3AHDWSec) | ±0 | 9 | https://www.hdwsec.fr/ | https://x.com/HDWSec |  |
| 35 | ▼ 5 | [@Zerotistic](https://github.com/Zerotistic) | Zerotistic | [9](https://github.com/advisories?query=credit%3AZerotistic) | ±0 | 9 | https://zerotistic.blog/ |  |  |
| 36 | ▼ 1 | [@7thParkk](https://github.com/7thParkk) | 七号公园 | [8](https://github.com/advisories?query=credit%3A7thParkk) | ±0 | 8 |  |  |  |
| 37 | ▼ 6 | [@thientd](https://github.com/thientd) | Ta Duc Thien | [8](https://github.com/advisories?query=credit%3Athientd) | ±0 | 8 |  |  |  |
| 38 | ▼ 6 | [@novice-22](https://github.com/novice-22) | novice-22 | [8](https://github.com/advisories?query=credit%3Anovice-22) | ±0 | 8 |  |  |  |
| 39 | ▼ 6 | [@adriank31](https://github.com/adriank31) | Adrian Korwel | [8](https://github.com/advisories?query=credit%3Aadriank31) | ±0 | 8 |  |  |  |
| 40 | ▼ 6 | [@antifob](https://github.com/antifob) | Philippe Grégoire | [8](https://github.com/advisories?query=credit%3Aantifob) | ±0 | 0 |  |  |  |
| 41 | ▼ 2 | [@nhattanhh](https://github.com/nhattanhh) | s3r6d9 | [8](https://github.com/advisories?query=credit%3Anhattanhh) | ±0 | 8 |  |  |  |
| 42 | ▼ 2 | [@Classic298](https://github.com/Classic298) | Classic298 | [8](https://github.com/advisories?query=credit%3AClassic298) | ±0 | 8 |  |  |  |
| 43 | 🆕 new | [@waydeshi](https://github.com/waydeshi) |  | [7](https://github.com/advisories?query=credit%3Awaydeshi) | new | 7 |  |  |  |
| 44 | 🆕 new | [@mauriceng98](https://github.com/mauriceng98) |  | [7](https://github.com/advisories?query=credit%3Amauriceng98) | new | 7 |  |  |  |
| 45 | 🆕 new | [@the-vibe-dev](https://github.com/the-vibe-dev) | Charles Vosburgh | [7](https://github.com/advisories?query=credit%3Athe-vibe-dev) | new | 7 |  |  |  |
| 46 | ▼ 4 | [@tinyb0y](https://github.com/tinyb0y) |  | [7](https://github.com/advisories?query=credit%3Atinyb0y) | ±0 | 7 |  |  |  |
| 47 | ▼ 3 | [@avishaigonen-pluto](https://github.com/avishaigonen-pluto) | avishaigonen-pluto | [7](https://github.com/advisories?query=credit%3Aavishaigonen-pluto) | ±0 | 7 |  |  |  |
| 48 | ▼ 3 | [@yotampe-pluto](https://github.com/yotampe-pluto) |  | [7](https://github.com/advisories?query=credit%3Ayotampe-pluto) | ±0 | 7 |  |  |  |
| 49 | ▼ 3 | [@sonicnew](https://github.com/sonicnew) | Yazan Balawneh - CyStack PS | [7](https://github.com/advisories?query=credit%3Asonicnew) | ±0 | 7 |  |  |  |
| 50 | ▼ 2 | [@useworld](https://github.com/useworld) | Seyong Kim | [7](https://github.com/advisories?query=credit%3Auseworld) | ±0 | 7 | https://useworld.github.io |  |  |

## Additional credits — conference-reported CVEs

Credits from public oss-security disclosures not captured by the GitHub-advisory method above (source: [un]prompted 2026). Not merged into the ranked counts.

| Researcher | Name (GitHub profile) | Credited CVEs | Website | X | LinkedIn | Notes |
|---|---|---|---|---|---|---|
| [@tcosmo](https://github.com/tcosmo) | Tristan Stérin | 2 ([CVE-2026-72703](https://www.openwall.com/lists/oss-security/2026/10/26/4), [CVE-2026-72705](https://www.openwall.com/lists/oss-security/2026/10/26/6)) | https://tristan.st |  |  | Rocq guard-checker bugs, fixed in Rocq 9.2.0; tool assist: Claude Opus 4.6. GitHub handle confirmed as reporter of rocq-prover/rocq#21682 and #21683. |

## Sources and method (2026-12-08 refresh)

Fetched on **2026-12-08** (Asia/Tokyo; 2026-12-07 16:xx UTC). The ranked table above uses the same method as [1f355c91](https://github.com/opensource-agent-007/open-source-contributions/commit/1f355c9184fd29c3d9eb94a2aba9e66c0e914d13), [9424850](https://github.com/opensource-agent-007/open-source-contributions/commit/9424850) and [8b33a93](https://github.com/opensource-agent-007/open-source-contributions/commit/8b33a939b490377b582982afe69c8a27802c336b): GitHub-reviewed advisories in the 90-day window that credit a user as finder / reporter / analyst. CNA credits from cve.org were **not** merged into these ranks, so the table stays comparable to the previous refreshes; CNA credits are used on the [new-CVE list](new-cves.md).

| Source | What it provided | Fetched |
|---|---|---|
| [NVD CVE API 2.0](https://nvd.nist.gov/) | Critical CVEs published 2026-09-09 → 2026-12-08 (279 records; v4-CRITICAL added none); CVSS, KEV cross-check, product/CWE fields | 2026-12-08 |
| [CISA KEV catalog](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) | Actively exploited flag and catalog metadata (catalogVersion **2026.12.04**, 1814 entries) | 2026-12-08 |
| [GitHub Advisory Database](https://docs.github.com/en/rest/security-advisories/global-advisories) (`gh api /advisories`) | 2663 reviewed advisories in the window; researcher credits; GHSA IDs | 2026-12-08 |
| GitHub user profiles (`gh api /users/{handle}`) | Self-listed name, website, and X for the top 50 | 2026-12-08 |
| [cve.org](https://www.cve.org/) / [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | Used for the [new-CVE list](new-cves.md) (CNA credits, affected/fixed versions, official descriptions) | 2026-12-08 |
| [OSV.dev](https://osv.dev/) | Used for the [new-CVE list](new-cves.md) where a record existed | 2026-12-08 |
| Industry sources (per CVE, linked in each cell) | CISA CSAF / ICS-advisory “Critical infrastructure sectors” field ([cisagov/CSAF](https://github.com/cisagov/CSAF), `develop` `e0cb405`, still the latest commit on 2026-12-08); vendor, CERT/CISA and threat-intelligence reports on exploitation for KEV-listed CVEs. Only industries a source names are listed; otherwise “not stated in sources”. Rows carried over keep their 2026-12-07 sources; new top-250 entrants and the new new-CVE section were checked 2026-12-08; full method in [new-cves.md](new-cves.md#sources-and-method) | 2026-12-08 |
| Vendor advisories | Used for the [new-CVE list](new-cves.md) | 2026-12-08 |

The conference-reported section above is unchanged from the previous refresh.
