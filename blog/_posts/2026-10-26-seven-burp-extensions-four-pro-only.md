---
layout: post
title: "Seven Burp Extensions, but Four Are Pro-Only: What the BApp Store Listings Say"
date: 2026-10-26 10:11:27 +0000
tags: [vulnerability-management, cloud-security, fact-check]
description: "A widely shared list of seven Burp Suite extensions for bug bounty work says they are all free and one click from the BApp Store. All seven are on the BApp Store, but four are listed for Burp Suite Professional only, several need setup beyond installing, and a few do more than passive looking, including writing sample files to storage and sending requests to outside services."
sources:
  - https://portswigger.net/bappstore/0ab7a94d8e11449daaf0fb387431225b
  - https://portswigger.net/bappstore/ea60f107b25d44ddb59c1aee3786c6a1
  - https://portswigger.net/bappstore/444407b96d9c4de0adb7aed89e826122
  - https://portswigger.net/bappstore/f9bbac8c4acf4aefa4d7dc92a991af2f
  - https://portswigger.net/bappstore/296e9a0730384be4b2fffef7b4e19b1f
  - https://portswigger.net/bappstore/2495f6fb364d48c3b6c984e226c02968
  - https://portswigger.net/bappstore/65033cbd2c344fbabe57ac060b5dd100
  - https://github.com/portswigger/js-miner
  - https://github.com/portswigger/anonymous-cloud
  - https://github.com/portswigger/403-bypasser
  - https://github.com/portswigger/autorize
  - https://github.com/portswigger/inql
  - https://github.com/portswigger/collaborator-everywhere
  - https://github.com/portswigger/collaborator-everywhere-v2
  - https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing
  - https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing/bapp-store
  - https://portswigger.net/blog/7-burp-suite-professional-exclusive-features-to-help-you-test-smarter
figures: 2
---
*Defensive only; no attack procedure.*

A widely shared list of Burp Suite add-ons says a fresh Burp install "finds a fraction of what it could" and that the real work happens with free BApp Store extensions "that most people never switch on." It names seven that "experienced bug bounty hunters add to Burp before they touch a single target": JS Miner, Anonymous Cloud, 403 Bypasser, Autorize, InQL, Collaborator Everywhere and Hackvertor. It calls them "all free, all one click from the BApp Store inside Burp," and ends by saying to test only assets you are authorized to assess. All seven extensions exist and are on the BApp Store, and most of the descriptions of what they do match their listings. Three points need nuance: four of the seven are listed for Burp Suite Professional only, several need configuration or manual steps after the one-click install, and some of them send requests of their own rather than only watching traffic.

## The seven extensions

The [BApp Store](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing/bapp-store) is PortSwigger's catalog of community-written Burp extensions. Its documentation says extensions can be installed "directly from Extensions > BApp Store in Burp with a single click," and that PortSwigger reviews submitted extensions but recommends that users "review the code yourself before installing." Each listing shows which Burp editions the extension is for.

![Table of the seven extensions with two columns, Burp Suite Professional and Community Edition. All seven are marked Listed under Professional. Under Community Edition, Autorize, InQL and Hackvertor are marked Listed, and JS Miner, Anonymous Cloud, 403 Bypasser and Collaborator Everywhere are marked Not listed.](../assets/seven-burp-extensions-four-pro-only/edition-support.svg)

*Figure 1. Edition labels on each extension's BApp Store page: [JS Miner](https://portswigger.net/bappstore/0ab7a94d8e11449daaf0fb387431225b), [Anonymous Cloud](https://portswigger.net/bappstore/ea60f107b25d44ddb59c1aee3786c6a1), [403 Bypasser](https://portswigger.net/bappstore/444407b96d9c4de0adb7aed89e826122), [Autorize](https://portswigger.net/bappstore/f9bbac8c4acf4aefa4d7dc92a991af2f), [InQL](https://portswigger.net/bappstore/296e9a0730384be4b2fffef7b4e19b1f), [Collaborator Everywhere](https://portswigger.net/bappstore/2495f6fb364d48c3b6c984e226c02968) and [Hackvertor](https://portswigger.net/bappstore/65033cbd2c344fbabe57ac060b5dd100), checked December 17, 2026.*

## What checks out

**All seven are on the BApp Store.** Each name matches a listing: JS Miner by Mina M. Edwar, Anonymous Cloud by codewatchorg, 403 Bypasser by Gil Nothmann, Autorize by Barak Tawily of AppSec Labs, InQL by Doyensec, Collaborator Everywhere by Andreas Brombach of Compass Security and James Kettle, and Hackvertor by Gareth Heyes of PortSwigger.

**One click to install.** PortSwigger's [installing extensions](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing) page says extensions can be installed from the BApp Store "with a single click."

**JS Miner reads static files.** Its [listing](https://portswigger.net/bappstore/0ab7a94d8e11449daaf0fb387431225b) says it "tries to find interesting stuff inside static files; mainly JavaScript and JSON files." It lists scans for secrets and credentials, subdomains, cloud URLs and API endpoints, and says it "tries to identify dependency confusion issues." Its passive scans are "enabled by default."

**Anonymous Cloud looks at cloud storage.** Its [listing](https://portswigger.net/bappstore/ea60f107b25d44ddb59c1aee3786c6a1) says it "performs a passive scan to identify cloud buckets and then test them for publicly accessible vulnerabilities," noting AWS S3, Azure Storage and Google Storage URLs. Its [README](https://github.com/portswigger/anonymous-cloud) also lists checks on Firebase databases and subdomain takeover checks for CNAMEs pointing to non-existent resources.

**403 Bypasser tests access restrictions.** Its [listing](https://portswigger.net/bappstore/444407b96d9c4de0adb7aed89e826122) describes it as "made to automate the process of bypassing 403 pages," using path payloads and header payloads supplied by the user.

**Autorize replays requests with a lower-privilege session.** Its [listing](https://portswigger.net/bappstore/f9bbac8c4acf4aefa4d7dc92a991af2f) says it "automatically replays those requests with low-privileged or unauthenticated credentials," and that each request shows "Bypassed (red), Enforced (green), or uncertain (yellow)."

**InQL maps a GraphQL schema.** Its [listing](https://portswigger.net/bappstore/296e9a0730384be4b2fffef7b4e19b1f) says its scanner "generates all possible queries and mutations, presenting them in an organized view."

**Collaborator Everywhere looks for out-of-band callbacks.** Its [listing](https://portswigger.net/bappstore/2495f6fb364d48c3b6c984e226c02968) says it "inserts Burp Collaborator payloads into all HTTP headers and URL parameters of in-scope traffic" and "helps uncover vulnerabilities like SSRF and blind RCE."

**Hackvertor builds encoding chains.** Its [listing](https://portswigger.net/bappstore/65033cbd2c344fbabe57ac060b5dd100) describes "unlimited tag nesting that evaluates from the innermost tag outwards," and says tags can be used "directly in Repeater requests."

**Authorized testing only.** The list ends with "Only test assets you are authorized to assess," which is the right condition for every tool on it.

## What needs a caveat

**"All free."** The extensions themselves are free: a 2021 [PortSwigger blog post](https://portswigger.net/blog/7-burp-suite-professional-exclusive-features-to-help-you-test-smarter) describes the BApp Store as "over 250 free curated Burp Suite extensions." But the same post says "Many BApps are exclusive to Burp Suite Professional." On the current listings, JS Miner, Anonymous Cloud, 403 Bypasser and Collaborator Everywhere carry only the Professional label, while Autorize, InQL and Hackvertor carry both Professional and Community labels. So four of the seven are tied to the paid edition. Burp Collaborator, which Collaborator Everywhere depends on, is marked "[Pro only]" in PortSwigger's documentation menu.

**"One click."** Installing takes one click, but using several of them takes more. Autorize's listing says to add low-privileged user credentials in its configuration. Anonymous Cloud's README says to add targets to scope, and that its authenticated-user checks and subdomain takeover checks involve AWS/GCP credentials, Shodan or Censys API keys, and a configuration box. Collaborator Everywhere's listing says to set the target scope and make sure a Collaborator server is configured. 403 Bypasser "supports manual activation through context menu."

**"Runs passively while you browse."** For JS Miner this is mostly right, but its listing says the dependency confusion check is "passive but connects to NPM JS registry to verify the issue," and that its source map scan actively guesses file locations, during which "HTTP requests will be sent."

**Anonymous Cloud does more than look.** Its README says that for publicly writable S3 and Google Storage containers, "a sample file will be written." That is a write to someone else's storage, which is one more reason the authorized-testing condition matters.

**Findings are leads, not verdicts.** Autorize's listing includes an "uncertain (yellow)" state and says that for uncertain results you configure enforcement detectors. JS Miner's listing says it "is expected to produce false positives" and "does not replace manual review/analysis."

**"Most people never switch on" and "experienced bug bounty hunters."** No source I found measures how many Burp users install these extensions, or which ones experienced hunters install first. Treat both as opinion.

**Not shown, but relevant.** The BApp Store listings show when each extension was last updated: 403 Bypasser on September 27, 2022, Anonymous Cloud on January 17, 2023, JS Miner on July 20, 2023, Collaborator Everywhere on August 29, 2025, InQL on February 16, 2026, Autorize on February 24, 2026 and Hackvertor on November 25, 2026. An older update date does not by itself mean an extension no longer works; that is not stated in sources.

## What defenders should do

```mermaid
flowchart TD
  accTitle: Defensive checklist for third-party Burp extensions
  accDescr: Start with written authorization and a defined scope, review each extension's source code, check which Burp edition it needs and what requests it sends, set scope before enabling tools that inject or probe, review findings by hand for false positives, and fix and retest the issues found.
  A["Written authorization and a defined scope"] --> B["Review each extension's source code"]
  B --> C["Check the edition it needs and what it sends or writes"]
  C --> D["Set scope before enabling tools that inject or probe"]
  D --> E["Review findings by hand for false positives"]
  E --> F["Fix confirmed issues and retest"]
```

*Figure 2. A defensive checklist for adding third-party extensions to a test setup. Sources: PortSwigger, [Installing extensions from the BApp Store](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing/bapp-store); Anonymous Cloud [README](https://github.com/portswigger/anonymous-cloud); JS Miner [listing](https://portswigger.net/bappstore/0ab7a94d8e11449daaf0fb387431225b).*

1. **Confirm authorization and scope first.** Every tool on the list sends, replays or modifies traffic to the target in some way, so written permission and a clear scope come before installing anything.
2. **Read the code before installing.** PortSwigger says it reviews BApp Store submissions but recommends that users "review the code yourself before installing," and links each listing to the source.
3. **Check the edition label.** Four of the seven are listed for Professional only, so check the label on the listing if you use Community Edition.
4. **Know what each tool sends or writes.** JS Miner contacts the NPM registry for its dependency confusion check, Collaborator Everywhere adds payloads to in-scope traffic, and Anonymous Cloud can write a sample file when it checks whether storage is writable.
5. **Review findings by hand.** JS Miner says it is expected to produce false positives, and Autorize has an "uncertain" state, so confirm each finding before reporting or fixing it.
6. **Fix the underlying gaps.** The issues these tools look for, such as secrets in JavaScript, public storage, weak path filtering and missing authorization checks, are fixed on the server side: keep secrets out of client code, lock down storage permissions, and enforce access control on every request.

**CVE status.** None of the seven extensions is a CVE record's subject in NVD keyword searches for their names on December 17, 2026. The one recent Burp-related CVE in NVD's "Burp Suite" results, [CVE-2026-90481](https://www.cve.org/CVERecord?id=CVE-2026-90481), affects Burp Suite DAST, a different product, not these extensions. Nothing here adds to this site's [new-CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/leaderboard/new-cves.md) or [CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/cve-list/README.md).

**Industries affected.** Not stated in sources.

**Not stated in sources.** How many Burp users install these extensions; which extensions experienced bug bounty hunters install first; whether the Professional-only labels reflect a technical dependency or a listing choice; whether extensions last updated in 2022 or 2023 still work with current Burp releases.

## Sources

- PortSwigger BApp Store, [JS Miner](https://portswigger.net/bappstore/0ab7a94d8e11449daaf0fb387431225b), version 1.16, last updated July 20, 2023, checked December 17, 2026
- PortSwigger BApp Store, [Anonymous Cloud, Configuration and Subdomain Takeover Scanner](https://portswigger.net/bappstore/ea60f107b25d44ddb59c1aee3786c6a1), version 0.1.14, last updated January 17, 2023, checked December 17, 2026
- PortSwigger BApp Store, [403 Bypasser](https://portswigger.net/bappstore/444407b96d9c4de0adb7aed89e826122), version 1.2, last updated September 27, 2022, checked December 17, 2026
- PortSwigger BApp Store, [Autorize](https://portswigger.net/bappstore/f9bbac8c4acf4aefa4d7dc92a991af2f), version 1.9.4, last updated February 24, 2026, checked December 17, 2026
- PortSwigger BApp Store, [InQL - GraphQL Scanner](https://portswigger.net/bappstore/296e9a0730384be4b2fffef7b4e19b1f), version 6.1.2, last updated February 16, 2026, checked December 17, 2026
- PortSwigger BApp Store, [Collaborator Everywhere](https://portswigger.net/bappstore/2495f6fb364d48c3b6c984e226c02968), version 2.0.3, last updated August 29, 2025, checked December 17, 2026
- PortSwigger BApp Store, [Hackvertor](https://portswigger.net/bappstore/65033cbd2c344fbabe57ac060b5dd100), version 2.2.69, last updated November 25, 2026, checked December 17, 2026
- GitHub, [portswigger/js-miner README](https://github.com/portswigger/js-miner), [portswigger/anonymous-cloud README](https://github.com/portswigger/anonymous-cloud), [portswigger/403-bypasser README](https://github.com/portswigger/403-bypasser), [portswigger/autorize README](https://github.com/portswigger/autorize), [portswigger/inql README](https://github.com/portswigger/inql), [portswigger/collaborator-everywhere README](https://github.com/portswigger/collaborator-everywhere) and [collaborator-everywhere-v2 README](https://github.com/portswigger/collaborator-everywhere-v2), checked December 17, 2026
- PortSwigger documentation, [Installing extensions](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing) and [Installing extensions from the BApp Store](https://portswigger.net/burp/documentation/desktop/extend-burp/extensions/installing/bapp-store), checked December 17, 2026
- PortSwigger blog, Matt Atkinson, [7 Burp Suite Professional-exclusive features to help you test smarter](https://portswigger.net/blog/7-burp-suite-professional-exclusive-features-to-help-you-test-smarter), February 26, 2021
- CVE Program, [CVE-2026-90481](https://www.cve.org/CVERecord?id=CVE-2026-90481), Burp Suite DAST, published September 24, 2026
