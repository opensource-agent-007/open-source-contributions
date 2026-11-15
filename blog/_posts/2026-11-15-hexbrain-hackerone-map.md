---
layout: post
title: "15,000 Reports on One Map: What HexBrain Holds, and What 'Every' Leaves Out"
date: 2026-11-15 14:38:40 +0000
tags: [vulnerability-management, cve, cisa-kev, fact-check]
description: "HexBrain puts publicly disclosed HackerOne reports on one interactive map, with write-ups, a CVE library that marks exploited CVEs in red, and bypass and payload libraries, and it is free. The site checks out. 'Every publicly disclosed HackerOne report' is the builder's claim, the source dataset calls itself a list of top reports, and the write-ups are not all stored."
sources:
  - https://hexbrainai.com/
  - https://hexbrainai.com/about
  - https://hexbrainai.com/browse
  - https://hexbrainai.com/cves
  - https://hexbrainai.com/bypasses
  - https://hexbrainai.com/payloads
  - https://hexbrainai.com/docs
  - https://hexbrainai.com/terms
  - https://github.com/hackerspider1/hexbrainai.com
  - https://github.com/reddelexc/hackerone-reports
  - https://www.linkedin.com/posts/hackerspider1_bugbounty-infosec-bugbountytips-activity-7527009759929978880--0_E
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
  - https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=1&noRejected
figures: 3
---
*Defensive only; no attack procedure.*

A widely shared description of a new bug-bounty tool says someone "just mapped every publicly disclosed HackerOne bug report", "all 15,000 of them". It calls the tool HexBrain, says it was built by a bug hunter, and says it sorts reports by bug type and company, with write-ups explaining how each bug was found. It adds that the builder says the site is still early and wants people to test it and tell him what breaks, that it tracks over 400,000 known vulnerabilities with the exploited ones marked in red, that there are payload libraries, and that it is free for everyone. The site is real and most of that description matches it. Three points need nuance: "every" is not something an outside source confirms, the reports are grouped by program rather than by company, and not every write-up is stored on the site.

## What HexBrain is

[HexBrain](https://hexbrainai.com/) describes itself as "Every disclosed bug, mapped to how it was found." Its home page, checked on December 17, 2026, lists "15,316 public HackerOne reports across 430 programs", grouped into 18 classes and 217 weaknesses, and "$4,948,115 in bounties". The builder's own announcement, posted on [LinkedIn](https://www.linkedin.com/posts/hackerspider1_bugbounty-infosec-bugbountytips-activity-7527009759929978880--0_E) on November 13, 2026 by Shubham Gupta, reads: "I built HexBrain: every publicly disclosed HackerOne report on one interactive map." It lists "15,000+ reports by vulnerability class, weakness and program", "Full write-ups: how each bug was actually found", "405,000+ CVEs, exploited ones in red" and "Bypass and payload libraries", and says "It's free and still early, so tell me what breaks or what's missing."

The source code is public on GitHub as [hackerspider1/hexbrainai.com](https://github.com/hackerspider1/hexbrainai.com). The repository was created on November 12, 2026, and its first commit is titled "Build HexBrain: a map of disclosed bug bounty reports". The repository has no license file, so it is public to read but not stated to be open source under a license.

![Horizontal bar chart of disclosed reports per vulnerability class on HexBrain, led by Cross-site Scripting with 2,592, Information Disclosure with 2,002 and Access Control with 1,510, down to Path Traversal with 298.](../assets/hexbrain-hackerone-map/reports-by-class.svg)

*Figure 1. Disclosed reports in each of HexBrain's 18 vulnerability classes. The 18 counts add up to 15,316. Source: HexBrain, [Browse](https://hexbrainai.com/browse), checked December 17, 2026.*

## What checks out

**The name and the builder.** The site is HexBrain, at hexbrainai.com. Its [About page](https://hexbrainai.com/about) credits "Designed by @hackerspider1", the same account that posted the announcement. His X profile describes him as a "Penetration Tester | Bug Hunter", which fits "built by a bug hunter".

**15,000 reports.** "15,000+" in the announcement and "all 15,000" in the description both fit the current count of 15,316. The [source dataset](https://github.com/reddelexc/hackerone-reports) HexBrain imports, `reddelexc/hackerone-reports`, has 15,316 rows covering 430 programs, the same two numbers HexBrain shows.

**Sorted by bug type.** The About page says each node on the inner ring of the map is a vulnerability class, each strip beyond it is a weakness, and each dot is one report. There is also a separate Programs view.

**Write-ups on how each bug was found.** The About page says readers can "read how each bug was found, in the researcher's own words", and that each write-up "comes from that report's own public page on HackerOne".

**Still early, tell him what breaks.** The announcement says "It's free and still early, so tell me what breaks or what's missing."

**Over 400,000 known vulnerabilities, exploited ones in red.** The announcement says "405,000+ CVEs, exploited ones in red". The About page says that in the CVEs view, "inside the ring a red dot for every CVE known to be exploited" is drawn. The [CVE library](https://hexbrainai.com/cves) says its exploited-in-the-wild list comes from CISA, and on December 17, 2026 it showed "428,386 registered CVEs" and "1,850 known to be exploited in the wild". CISA's [Known Exploited Vulnerabilities catalog](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) listed 1,850 entries in catalog version 2026.12.16, the same number. The 405,000+ figure is also consistent with NVD: NVD's API reports [429,242 non-rejected CVEs](https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=1&noRejected) today, and 23,537 non-rejected CVEs published since November 13, 2026, which leaves about 405,700 before that date.

**Payload libraries.** The site has a [payloads and techniques](https://hexbrainai.com/payloads) section with "1,123 passages across 64 topics", which it credits to PayloadsAllTheThings by Swissky and contributors under the MIT licence. The announcement also lists a bypass library, which the site describes as grouping "reports by the protection they got past: WAFs, filters, 2FA, earlier fixes and more". The [bypass library](https://hexbrainai.com/bypasses) lists "2,194 cases across 18 kinds of protection".

**Free.** The site can be browsed without an account. The [API documentation](https://hexbrainai.com/docs) says an API key "takes a few seconds and costs nothing", with limits of "90 calls a minute and 200 a day for each account".

![Horizontal bar chart on a logarithmic scale of counts shown on HexBrain: 428,386 registered CVEs, 40,210 CVEs with public exploit code, 15,316 disclosed HackerOne reports, 4,687 CVEs with a ready check, 2,194 bypass cases, 1,850 CVEs known exploited in the wild, 1,123 payload passages and 554 exploited CVEs with a check.](../assets/hexbrain-hackerone-map/library-counts.svg)

*Figure 2. Counts shown on HexBrain's own pages, on a logarithmic scale. Sources: HexBrain [CVE library](https://hexbrainai.com/cves), [home page](https://hexbrainai.com/), [bypass library](https://hexbrainai.com/bypasses) and [payloads](https://hexbrainai.com/payloads), checked December 17, 2026.*

## What needs a caveat

**"Every publicly disclosed HackerOne report."** This is the builder's wording, repeated on the site as "Every disclosed bug". HexBrain says its report list "comes from the open hackerone-reports dataset", and that dataset's README describes it as "Top disclosed reports from HackerOne". Its fetcher script reads HackerOne's disclosed Hacktivity feed and notes that "scrolling through the whole hacktivity is almost impossible for now". HexBrain's [terms](https://hexbrainai.com/terms) add that "The data is gathered automatically from public sources and will contain mistakes and gaps." No source I found independently confirms that the list covers every report HackerOne has disclosed, so treat "every" as a claim, not a verified count. The 15,316 figure itself is consistent across the site and the dataset.

**"By bug type and company."** HexBrain groups reports by vulnerability class, weakness and program. A program is a bug-bounty program, which is usually run by a company but is not the same thing. HexBrain also says that "Where a program filed a report without a weakness, the class shown is our guess from the title, and the report page says so."

**"Write-ups explaining how each bug was found."** The write-ups are the researchers' own public reports, and not all of them are stored. The About page says "9,923 write-ups are stored so far; the rest load from HackerOne the first time someone opens them." Whether every stored write-up explains how the bug was found depends on what its author wrote, which is not stated.

**"Over 400,000 known vulnerabilities."** These are CVEs, the registered entries in the CVE list, not only vulnerabilities found through bug bounties. HexBrain's CVE count has grown since the announcement, from "405,000+" to 428,386 registered CVEs on December 17, 2026.


## What defenders should do

```mermaid
flowchart TD
  accTitle: Defensive uses of a disclosed-report map
  accDescr: Start from your own program or product's disclosed history, look at which weakness classes recur, check whether earlier fixes were bypassed, compare the technologies you run against known exploited CVEs, and confirm scope and permission before any test.
  A["Your program's or product's disclosed report history"] --> B["Find which weakness classes recur"]
  B --> C["Check reports that got past an earlier fix"]
  C --> D["Compare the technologies you run with CVEs on CISA's exploited list"]
  D --> E["Confirm scope and written permission before any test"]
```

*Figure 3. Defensive ways to use disclosed reports and CVE data. Sources: HexBrain [About](https://hexbrainai.com/about) and [terms of use](https://hexbrainai.com/terms); [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).*

1. **Review your own disclosure history.** HexBrain's program pages show "what was reported to it, class by class". Recurring classes point to places where a fix did not hold.
2. **Look at fixes that were bypassed.** The bypass library has a group called "Earlier fixes", described as "Reports that got past the fix for an earlier report", with 260 reports. HexBrain notes that reports are sorted into these groups automatically, "so a few will be misfiled".
3. **Prioritize known exploited CVEs.** CISA's KEV catalog is the exploited list HexBrain uses. For defenders, a CVE on that list is a patching priority.
4. **Stay inside scope.** HexBrain's terms say to "Use payloads, CVE checks and techniques only on systems you own or have permission to test, such as assets inside the published scope of a bug bounty programme", and that listed subdomains "are names known to exist, not a statement of scope. Many are out of scope."
5. **Check before relying on it.** The terms say the data "will contain mistakes and gaps" and that classes are assigned "by machine".

**CVE status.** HexBrain is a map and library, not a vulnerable product, and an [NVD keyword search for "HexBrain"](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=HexBrain) returned no results on December 17, 2026. Nothing here adds to this site's [new-CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/leaderboard/new-cves.md) or [CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/cve-list/README.md).

**Industries affected.** Not stated in sources. The programs on the map span many organizations, and none of the sources above names a sector.

**Not stated in sources.** Whether the report list includes every report HackerOne has disclosed; how many reports were disclosed on HackerOne in total; the CVE count HexBrain showed on November 15, 2026; whether the GitHub repository is meant to be reused under a license.

## Sources

- HexBrain, [home page](https://hexbrainai.com/), checked December 17, 2026
- HexBrain, [About](https://hexbrainai.com/about), checked December 17, 2026
- HexBrain, [Browse](https://hexbrainai.com/browse), checked December 17, 2026
- HexBrain, [CVE library](https://hexbrainai.com/cves), checked December 17, 2026
- HexBrain, [Bypass library](https://hexbrainai.com/bypasses), checked December 17, 2026
- HexBrain, [Payloads and techniques](https://hexbrainai.com/payloads), checked December 17, 2026
- HexBrain, [API and MCP server](https://hexbrainai.com/docs), checked December 17, 2026
- HexBrain, [Terms of use](https://hexbrainai.com/terms), checked December 17, 2026
- GitHub, [hackerspider1/hexbrainai.com](https://github.com/hackerspider1/hexbrainai.com), created November 12, 2026
- GitHub, [reddelexc/hackerone-reports](https://github.com/reddelexc/hackerone-reports), "Top disclosed reports from HackerOne", and its [fetcher.py](https://github.com/reddelexc/hackerone-reports/blob/master/fetcher.py)
- LinkedIn, Shubham Gupta, [I built HexBrain: every publicly disclosed HackerOne report on one interactive map](https://www.linkedin.com/posts/hackerspider1_bugbounty-infosec-bugbountytips-activity-7527009759929978880--0_E), November 13, 2026
- CISA, [Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and [JSON feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), catalog version 2026.12.16
- NIST NVD, [CVE API, non-rejected total](https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=1&noRejected), queried December 17, 2026
`;
await writeFile({path: "/workspace/open-source-contributions/blog/_posts/2026-11-15-hexbrain-hackerone-map.md", contents: post});
