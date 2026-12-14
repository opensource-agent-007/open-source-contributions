# CVE researcher leaderboard (partial) — last 90 days

> **Data window:** CVEs published 2026-09-16 → 2026-12-15 · **Generated:** 2026-12-15
> **Methodology:** NVD CVE API 2.0 queried for CVEs in the window with CVSS v3 CRITICAL severity (274 records; v4-CRITICAL query returned none extra). Ranked by NVD CVSS base score (v4.0 if present, else v3.1/3.0; Primary score preferred), tie-break CISA KEV listing, then reference count, then recency. Cross-referenced with 2769 GitHub-reviewed advisories in the same window for GHSA IDs and researcher credits. CVSS scores, KEV flags and counts come from the cited sources (NVD, CISA KEV, GitHub Advisory Database) and are not independently scored.

> **Scope — partial leaderboard:** counts only GitHub-reviewed advisories published in the window that credit a GitHub user as **finder / reporter / analyst** (maintainer, coordinator and remediation credits excluded). NVD and most vendor CNAs do not publish per-researcher credit, so researchers credited elsewhere are missing. 1239 credited handles found; top 50 shown.
> **Profile links:** GitHub profile from the advisory credit; name, website and X are only what each person self-lists on their public GitHub profile. LinkedIn shown only when that self-listed website is a LinkedIn URL. No other links were searched for or inferred.
> **Movement:** “Move” compares rank with the previous version (window 2026-09-09 → 2026-12-08, generated 2026-12-08); “Δ adv.” is the change in credited-advisory count. Windows differ by 7 days, so changes reflect advisories entering and leaving the window.

> **Also in this refresh:** [Newly listed CVEs](new-cves.md) — independent of researcher credit. The newest section (week of 2026-12-15, window 2026-12-09 → 2026-12-15) lists CVEs added to the [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) plus Critical CVEs **published** with an NVD CVSS base score of 9.8 or higher, with a plain-language summary, impact, sourced patch/fixed version, and update steps. Older sections are kept unchanged below it. Facts are linked to NVD, [cve.org](https://www.cve.org/), GitHub advisories, CISA KEV, OSV, and vendor advisories.

> **Industries most impacted (added 2026-12-07; refreshed 2026-12-15).** Top 250 CVEs ([table](../cve-list/README.md)): 4 of 250 have a sourced industry (3 of 14 KEV); 246 are “not stated in sources”. Most named: Energy (3, KEV 3), Communications (2, KEV 2), Critical Manufacturing (2, KEV 2), Education (2, KEV 2), Information Technology (2, KEV 2), Associations and non-profits (1, KEV 1). Newly listed CVEs ([new-cves.md](new-cves.md)): 10 of 95 have a sourced industry (10 of 56 KEV); 85 are “not stated in sources”. Most named: Commercial Facilities (3, KEV 3), Education (2, KEV 2), Energy (2, KEV 2), Financial Services (2, KEV 2), Government Services and Facilities (2, KEV 2), Healthcare and Public Health (2, KEV 2). This week’s new section (2026-12-09 → 2026-12-15): 2 of 17 rows have a sourced industry — CVE-2026-142748 (NemesIIS, .NET Framework): victim sectors Government Services and Facilities, Education, Manufacturing and engineering, Information Technology and Retail (Reuters, Sophos); CVE-2026-52910 (Linux kernel): product-level sectors from two CISA ICS advisories for Siemens SIMATIC S7-1500 MFP products. Full per-industry tables and per-CVE sources are in those two files; counts are mentions by a linked source, not severity.

| # | Move | Researcher | Name (GitHub profile) | Credited advisories | Δ adv. | With CVE | Website | X | LinkedIn |
|---|---|---|---|---|---|---|---|---|---|
| 1 | — | [@manus-use](https://github.com/manus-use) | Jace | [95](https://github.com/advisories?query=credit%3Amanus-use) | +1 | 84 |  |  |  |
| 2 | — | [@manus-pi](https://github.com/manus-pi) | Daniel Coles | [64](https://github.com/advisories?query=credit%3Amanus-pi) | +1 | 58 |  |  |  |
| 3 | — | [@arpitjain099](https://github.com/arpitjain099) | Arpit Jain | [50](https://github.com/advisories?query=credit%3Aarpitjain099) | ±0 | 47 | https://sites.mit.edu/arpitjay |  |  |
| 4 | — | [@EQSTLab](https://github.com/EQSTLab) | EQSTLab | [27](https://github.com/advisories?query=credit%3AEQSTLab) | -5 | 23 |  | https://x.com/EQSTLab |  |
| 5 | — | [@rexpository](https://github.com/rexpository) | Rex Liu | [23](https://github.com/advisories?query=credit%3Arexpository) | ±0 | 23 | https://rexliu.com | https://x.com/rex_liu |  |
| 6 | — | [@sondt99](https://github.com/sondt99) | Thai Son Dinh | [22](https://github.com/advisories?query=credit%3Asondt99) | +1 | 19 | https://nosiaht.com | https://x.com/_sondt_ |  |
| 7 | ▲ 4 | [@tonghuaroot](https://github.com/tonghuaroot) | tonghuaroot (童话) | [19](https://github.com/advisories?query=credit%3Atonghuaroot) | +4 | 17 | https://www.tonghuaroot.com |  |  |
| 8 | — | [@Gal3m](https://github.com/Gal3m) | Ali Sadeghi | [17](https://github.com/advisories?query=credit%3AGal3m) | ±0 | 16 |  | https://x.com/Gal3m |  |
| 9 | — | [@zuhairhalawa](https://github.com/zuhairhalawa) | Zuhair Halawa | [17](https://github.com/advisories?query=credit%3Azuhairhalawa) | ±0 | 14 | https://zuhairhalawa.com |  |  |
| 10 | — | [@MegaManSec](https://github.com/MegaManSec) | Joshua Rogers | [16](https://github.com/advisories?query=credit%3AMegaManSec) | ±0 | 16 | https://joshua.hu/ |  |  |
| 11 | ▲ 1 | [@stefan6419846](https://github.com/stefan6419846) | Stefan | [15](https://github.com/advisories?query=credit%3Astefan6419846) | ±0 | 15 |  |  |  |
| 12 | 🆕 new | [@ebickle](https://github.com/ebickle) | Eric Bickle | [14](https://github.com/advisories?query=credit%3Aebickle) | new | 14 |  |  |  |
| 13 | — | [@mrostamipoor](https://github.com/mrostamipoor) | Maryam Rostamipoor | [14](https://github.com/advisories?query=credit%3Amrostamipoor) | ±0 | 14 | https://mrostamipoor.github.io/ | https://x.com/MRostamipoor |  |
| 14 | — | [@alham-rizvi](https://github.com/alham-rizvi) | Alham Rizvi | [14](https://github.com/advisories?query=credit%3Aalham-rizvi) | ±0 | 13 | https://alhamrizvi.in |  |  |
| 15 | ▲ 7 | [@iaohkut-from-NightWolf-Team](https://github.com/iaohkut-from-NightWolf-Team) | iaohkut | [13](https://github.com/advisories?query=credit%3Aiaohkut-from-NightWolf-Team) | +2 | 10 |  |  |  |
| 16 | ▲ 5 | [@de3erve-hunter](https://github.com/de3erve-hunter) |  | [13](https://github.com/advisories?query=credit%3Ade3erve-hunter) | +1 | 13 |  |  |  |
| 17 | ▼ 2 | [@gistrec](https://github.com/gistrec) | Aleksandr Kovalko | [13](https://github.com/advisories?query=credit%3Agistrec) | ±0 | 13 |  |  |  |
| 18 | ▲ 6 | [@euriconicacio](https://github.com/euriconicacio) | Eurico Nicacio | [12](https://github.com/advisories?query=credit%3Aeuriconicacio) | +1 | 10 | https://euriconicacio.github.io/ |  |  |
| 19 | ▲ 6 | [@fg0x0](https://github.com/fg0x0) | fg0x0 | [12](https://github.com/advisories?query=credit%3Afg0x0) | +1 | 12 | https://youtube.com/fantasm |  |  |
| 20 | ▲ 8 | [@Pig-Tail](https://github.com/Pig-Tail) | Thepigtails | [12](https://github.com/advisories?query=credit%3APig-Tail) | +2 | 12 |  | https://x.com/jgonzalezmilla |  |
| 21 | ▼ 3 | [@eros938](https://github.com/eros938) | Khizar Ali Shah | [12](https://github.com/advisories?query=credit%3Aeros938) | ±0 | 12 | https://eros-98.vercel.app |  |  |
| 22 | ▼ 3 | [@hash3liZer](https://github.com/hash3liZer) | Shameer Kashif (Shiri) | [12](https://github.com/advisories?query=credit%3Ahash3liZer) | ±0 | 12 | https://shameerkashif.me |  |  |
| 23 | ▼ 3 | [@arkmarta](https://github.com/arkmarta) | Arkadiusz Marta | [12](https://github.com/advisories?query=credit%3Aarkmarta) | ±0 | 10 | https://resource.re |  |  |
| 24 | ▼ 7 | [@koyokr](https://github.com/koyokr) | Younghun Ko | [11](https://github.com/advisories?query=credit%3Akoyokr) | -1 | 11 | https://koyo.kr | https://x.com/koyo___ |  |
| 25 | ▼ 2 | [@NotAFlightRisk](https://github.com/NotAFlightRisk) | Peng | [11](https://github.com/advisories?query=credit%3ANotAFlightRisk) | ±0 | 9 | https://peng.ly |  |  |
| 26 | — | [@Shirshakhtml](https://github.com/Shirshakhtml) | Shirshak Roy | [11](https://github.com/advisories?query=credit%3AShirshakhtml) | ±0 | 9 |  |  |  |
| 27 | ▲ 6 | [@Str1ckl4nd](https://github.com/Str1ckl4nd) | Strickland | [10](https://github.com/advisories?query=credit%3AStr1ckl4nd) | +1 | 10 |  |  |  |
| 28 | ▼ 1 | [@sporkmonger](https://github.com/sporkmonger) | Bob Aman | [10](https://github.com/advisories?query=credit%3Asporkmonger) | ±0 | 10 | http://sporkmonger.com/ |  |  |
| 29 | — | [@iam-niranjan](https://github.com/iam-niranjan) | Niranjan Ganesan | [10](https://github.com/advisories?query=credit%3Aiam-niranjan) | ±0 | 10 | https://securityinsights.io/ |  |  |
| 30 | — | [@JellowBeanz26](https://github.com/JellowBeanz26) |  | [10](https://github.com/advisories?query=credit%3AJellowBeanz26) | ±0 | 6 |  |  |  |
| 31 | — | [@dinhvaren](https://github.com/dinhvaren) | Lương Nguyễn Ngọc Đình | [10](https://github.com/advisories?query=credit%3Adinhvaren) | ±0 | 10 | https://dinhvaren.io.vn |  |  |
| 32 | — | [@samuel871211](https://github.com/samuel871211) | 陳昱昇（YuSheng Chen） | [9](https://github.com/advisories?query=credit%3Asamuel871211) | ±0 | 9 | https://hackerone.com/yushengchen |  |  |
| 33 | ▲ 1 | [@HDWSec](https://github.com/HDWSec) |  | [9](https://github.com/advisories?query=credit%3AHDWSec) | ±0 | 9 | https://www.hdwsec.fr/ | https://x.com/HDWSec |  |
| 34 | ▼ 18 | [@DavidCarliez](https://github.com/DavidCarliez) | David Carliez | [9](https://github.com/advisories?query=credit%3ADavidCarliez) | -4 | 9 |  |  |  |
| 35 | — | [@Zerotistic](https://github.com/Zerotistic) | Zerotistic | [9](https://github.com/advisories?query=credit%3AZerotistic) | ±0 | 9 | https://zerotistic.blog/ |  |  |
| 36 | 🆕 new | [@XlabAITeam](https://github.com/XlabAITeam) | XlabAI | [8](https://github.com/advisories?query=credit%3AXlabAITeam) | new | 7 |  |  |  |
| 37 | 🆕 new | [@keenanwgn](https://github.com/keenanwgn) | Keenan | [8](https://github.com/advisories?query=credit%3Akeenanwgn) | new | 7 |  | https://x.com/Keenan7310 |  |
| 38 | ▲ 8 | [@tinyb0y](https://github.com/tinyb0y) |  | [8](https://github.com/advisories?query=credit%3Atinyb0y) | +1 | 8 |  |  |  |
| 39 | ▼ 3 | [@7thParkk](https://github.com/7thParkk) | 七号公园 | [8](https://github.com/advisories?query=credit%3A7thParkk) | ±0 | 8 |  |  |  |
| 40 | ▼ 3 | [@thientd](https://github.com/thientd) | Ta Duc Thien | [8](https://github.com/advisories?query=credit%3Athientd) | ±0 | 8 |  |  |  |
| 41 | ▼ 3 | [@novice-22](https://github.com/novice-22) | novice-22 | [8](https://github.com/advisories?query=credit%3Anovice-22) | ±0 | 8 |  |  |  |
| 42 | ▼ 3 | [@adriank31](https://github.com/adriank31) | Adrian Korwel | [8](https://github.com/advisories?query=credit%3Aadriank31) | ±0 | 8 |  |  |  |
| 43 | ▼ 3 | [@antifob](https://github.com/antifob) | Philippe Grégoire | [8](https://github.com/advisories?query=credit%3Aantifob) | ±0 | 0 |  |  |  |
| 44 | ▼ 3 | [@nhattanhh](https://github.com/nhattanhh) | s3r6d9 | [8](https://github.com/advisories?query=credit%3Anhattanhh) | ±0 | 8 |  |  |  |
| 45 | 🆕 new | [@Wunderlandmedia](https://github.com/Wunderlandmedia) | Wunderlandmedia | [7](https://github.com/advisories?query=credit%3AWunderlandmedia) | new | 0 | https://wunderlandmedia.com | https://x.com/kemalesensoy |  |
| 46 | 🆕 new | [@hibrian827](https://github.com/hibrian827) | Brian | [7](https://github.com/advisories?query=credit%3Ahibrian827) | new | 7 |  |  |  |
| 47 | 🆕 new | [@liangjs](https://github.com/liangjs) | liangjs | [7](https://github.com/advisories?query=credit%3Aliangjs) | new | 6 |  |  |  |
| 48 | 🆕 new | [@bugbunny-research](https://github.com/bugbunny-research) |  | [7](https://github.com/advisories?query=credit%3Abugbunny-research) | new | 6 |  |  |  |
| 49 | ▼ 2 | [@avishaigonen-pluto](https://github.com/avishaigonen-pluto) | avishaigonen-pluto | [7](https://github.com/advisories?query=credit%3Aavishaigonen-pluto) | ±0 | 7 |  |  |  |
| 50 | ▼ 2 | [@yotampe-pluto](https://github.com/yotampe-pluto) |  | [7](https://github.com/advisories?query=credit%3Ayotampe-pluto) | ±0 | 7 |  |  |  |

## Additional credits — conference-reported CVEs

Credits from public oss-security disclosures not captured by the GitHub-advisory method above (source: [un]prompted 2026). Not merged into the ranked counts.

| Researcher | Name (GitHub profile) | Credited CVEs | Website | X | LinkedIn | Notes |
|---|---|---|---|---|---|---|
| [@tcosmo](https://github.com/tcosmo) | Tristan Stérin | 2 ([CVE-2026-72703](https://www.openwall.com/lists/oss-security/2026/10/26/4), [CVE-2026-72705](https://www.openwall.com/lists/oss-security/2026/10/26/6)) | https://tristan.st |  |  | Rocq guard-checker bugs, fixed in Rocq 9.2.0; tool assist: Claude Opus 4.6. GitHub handle confirmed as reporter of rocq-prover/rocq#21682 and #21683. |

## Sources and method (2026-12-15 refresh)

Fetched on **2026-12-15** (Asia/Tokyo; 2026-12-14 16:xx UTC). The ranked table above uses the same method as [eb542ba](https://github.com/opensource-agent-007/open-source-contributions/commit/eb542ba6980e13960a2e5a30abe4095b1e28afd4), [1f355c91](https://github.com/opensource-agent-007/open-source-contributions/commit/1f355c9184fd29c3d9eb94a2aba9e66c0e914d13), [9424850](https://github.com/opensource-agent-007/open-source-contributions/commit/9424850) and [8b33a93](https://github.com/opensource-agent-007/open-source-contributions/commit/8b33a939b490377b582982afe69c8a27802c336b): GitHub-reviewed advisories in the 90-day window that credit a user as finder / reporter / analyst. CNA credits from cve.org were **not** merged into these ranks, so the table stays comparable to the previous refreshes; CNA credits are used on the [new-CVE list](new-cves.md).

| Source | What it provided | Fetched |
|---|---|---|
| [NVD CVE API 2.0](https://nvd.nist.gov/) | Critical CVEs published 2026-09-16 → 2026-12-15 (274 records; v4-CRITICAL added none); CVSS, KEV cross-check, product/CWE fields | 2026-12-15 |
| [CISA KEV catalog](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) | Actively exploited flag and catalog metadata (catalogVersion **2026.12.11**, 1826 entries) | 2026-12-15 |
| [GitHub Advisory Database](https://docs.github.com/en/rest/security-advisories/global-advisories) (`gh api /advisories`) | 2769 reviewed advisories in the window; researcher credits; GHSA IDs | 2026-12-15 |
| GitHub user profiles (`gh api /users/{handle}`) | Self-listed name, website, and X for the top 50 | 2026-12-15 |
| [cve.org](https://www.cve.org/) / [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | Used for the [new-CVE list](new-cves.md) (CNA credits, affected/fixed versions, official descriptions) | 2026-12-15 |
| [OSV.dev](https://osv.dev/) | Used for the [new-CVE list](new-cves.md) where a record existed | 2026-12-15 |
| Industry sources (per CVE, linked in each cell) | CISA CSAF / ICS-advisory “Critical infrastructure sectors” field ([cisagov/CSAF](https://github.com/cisagov/CSAF), `develop` `9a690a1`, the latest commit on 2026-12-15); vendor, CERT/CISA and threat-intelligence reports on exploitation for KEV-listed CVEs. Only industries a source names are listed; otherwise “not stated in sources”. Rows carried over keep their earlier sources (all 250 re-matched against the CSAF feed on 2026-12-15); new top-250 entrants and the new new-CVE section were checked 2026-12-15; full method in [new-cves.md](new-cves.md#sources-and-method) | 2026-12-15 |
| Vendor advisories | Used for the [new-CVE list](new-cves.md) | 2026-12-15 |

The conference-reported section above is unchanged from the previous refresh.
