---
layout: post
title: "Permanently Vulnerable: What Microsoft's November Update Means for Exchange 2016 and 2019"
date: 2026-11-24 06:02:51 +0000
tags: [microsoft, vulnerability-management]
description: "Microsoft now calls Exchange 2016 and 2019 permanently vulnerable. Nine fixes shipped only for SE. A small-business checklist."
source_reel: https://www.instagram.com/reel/DgHRCSIg2WK/
source_creator: "@technewsforsmes"
sources:
  - https://techcommunity.microsoft.com/blog/exchange/released-november-2026-exchange-server-security-updates/4570368
  - https://support.microsoft.com/en-us/servicing/exchange/server/update/2026/5133453
  - https://techcommunity.microsoft.com/blog/exchange/announcing-period-2-exchange-20162019-extended-security-update-esu-program/4511603
  - https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118207
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
  - https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/
figures: 3
---
Credit: this post was prompted by [@technewsforsmes](https://www.instagram.com/technewsforsmes/) (Tech News for SMEs)'s reel, [instagram.com/reel/DgHRCSIg2WK](https://www.instagram.com/reel/DgHRCSIg2WK/), posted November 24, 2026. It's a clear, practical warning aimed at small businesses, and it's accurate on the facts that matter. Two details need nuance, and one is a timing slip.

## What happened

Microsoft's Exchange Team published its November 2026 security updates on November 10. They cover only one product: Exchange Server Subscription Edition (SE). Then comes the sentence the reel is built around:

"Exchange Server 2016 and 2019 are no longer tested for vulnerabilities and there are no updates released. If you are using those versions of Exchange, you should consider them permanently vulnerable and should upgrade your organization immediately" ([Microsoft Exchange Team, Nov 10](https://techcommunity.microsoft.com/blog/exchange/released-november-2026-exchange-server-security-updates/4570368)).

That's unusually blunt language for a vendor about its own product.

## How we got here

The reel's timeline is right. Exchange 2016 and 2019 went out of support in October 2025. Microsoft offered a paid Extended Security Update programme from October 2025 to April 2026 ("Period 1"). It then announced a "Period 2" from the start of May through the end of October 2026 — six months — saying "there will be no further extensions." Customers had to re-purchase, even if they were in Period 1. On October 13, 2026, Microsoft updated that post: "We have released the final set of updates under the Exchange 2016/2019 ESU program. There will be no more updates released for Exchange 2016/2019" ([Microsoft, Period 2 ESU](https://techcommunity.microsoft.com/blog/exchange/announcing-period-2-exchange-20162019-extended-security-update-esu-program/4511603)). It also said Microsoft "will stop testing Exchange 2016 and 2019 for vulnerabilities."

```mermaid
flowchart TD
  accTitle: Exchange 2016 and 2019 support timeline
  accDescr: Support ended in October 2025. A paid extended security update Period 1 ran October 2025 to April 2026 and Period 2 from May to October 2026. On October 13, 2026 Microsoft released the final updates. On November 10 the Exchange Team called 2016 and 2019 permanently vulnerable.
  A["Oct 2025: end of support"] --> B["Oct 2025 to Apr 2026: ESU Period 1"] --> C["May to Oct 2026: ESU Period 2 (no further extensions)"] --> D["Oct 13, 2026: final updates released"] --> E["Nov 10, 2026: 'permanently vulnerable'; SE-only update"]
```

*Figure 1. Support timeline from Microsoft's [Period 2 ESU announcement](https://techcommunity.microsoft.com/blog/exchange/announcing-period-2-exchange-20162019-extended-security-update-esu-program/4511603) and the [November 2026 update post](https://techcommunity.microsoft.com/blog/exchange/released-november-2026-exchange-server-security-updates/4570368).*

## What the reel got right

**Nine fixes, only for SE.** Microsoft's KB5133453 for Exchange SE lists nine CVEs: two remote code execution flaws, four elevation of privilege, two spoofing and one denial of service ([KB5133453](https://support.microsoft.com/en-us/servicing/exchange/server/update/2026/5133453)). Microsoft's Security Update Guide rates one remote code execution flaw, CVE-2026-118207, Critical with a CVSS score of 8.8; the other, CVE-2026-118149, is rated Important, also 8.8 ([MSRC Security Update Guide](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118207)). As of CISA's catalog dated November 27, 2026, neither is listed as known exploited ([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)). There are no November fixes for 2016 or 2019.

![Bar chart of the nine CVEs fixed in the November 2026 Exchange Server SE update: four elevation of privilege, two remote code execution, two spoofing, one denial of service.](../assets/exchange-2016-2019-permanently-vulnerable/cve-types.svg)

*Figure 2. What the November 2026 update for Exchange Server SE fixed, by type. Source: Microsoft [KB5133453](https://support.microsoft.com/en-us/servicing/exchange/server/update/2026/5133453). Exchange 2016 and 2019 received no fixes.*

**"Assume they have the same holes."** Fair. Microsoft isn't saying each flaw is present in 2016 and 2019 — it's saying it no longer checks. For a defender, untested has to be treated as vulnerable.

**Leftover servers are the real risk.** The reel's best point is about businesses that "moved to Microsoft 365 years ago but left the old Exchange server running in the background because nobody was sure if it was safe to switch off." That's common in hybrid set-ups, where an on-premises Exchange server is often kept for management.

**Product name.** The reel once says "Exchange Service Subscription Edition." The official name is Exchange Server Subscription Edition (SE). Minor, but worth getting right when you're asking a provider for a quote.

## What needs nuance

**"If your email is in Microsoft 365, you're already protected."** Half right. Microsoft says "Exchange Online customers are already protected from the vulnerabilities addressed by these SUs and do not need to take any action other than updating any Exchange servers or Exchange Management tools workstations in their environment." Its FAQ adds that hybrid customers still need to install the update on their Exchange servers, "even if they are used only for management purposes." Your mailboxes are protected; a leftover on-premises server isn't. The reel makes that point itself thirty seconds later, but the "already protected" line on its own could reassure the wrong people.

**"This week's outage."** The reel references a cloud outage to argue against moving back on-premises. The big Microsoft 365 / Exchange Online outage ran from November 12 at 16:20 UTC to November 13 at 16:10 UTC — "just under 24 hours total" — and Microsoft's report called it "a technical issue not related to cyber or AI/agents" ([Ars Technica](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/)). The reel posted November 24, so it was the week before, not "this week." The argument still stands: a day without email is painful; an unpatched, internet-facing mail server that lets attackers in is worse. That's the creator's judgement, but it's a sound one.

## What it means for small businesses

Email servers are internet-facing by design, which makes them a recurring target. Exchange has a long history of high-profile exploitation; CISA's catalog includes many Exchange flaws, including an older Exchange deserialization bug added in April 2026 ([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)). A version that gets no more patches will accumulate flaws that stay open.

The reel draws the parallel with Windows 10's end of support, and the lesson is the same: every old system needs an upgrade plan with a committed date.

## Defensive takeaway: the SME checklist

1. **Ask one question.** As the reel puts it: "Do we have an Exchange server anywhere, including one left over from moving to Microsoft 365?" Include virtual machines and the comms-room box no one wants to touch.
2. **If yes, pick a date.** Move either to Exchange Online or to Exchange Server SE. Get it in writing from your IT provider.
3. **If it's a hybrid management server**, find out whether you still need it. If you do, it needs to be on a supported version.
4. **Until you move, reduce exposure.** Limit who and what can reach the server from the internet, and have someone watch it closely for signs of trouble.
5. **Keep backups and an incident plan.** If an unpatched server is compromised, you'll want to know what to restore and who to call.
6. **Don't confuse uptime with security.** Outages are a real business cost, but they aren't a reason to run software the vendor calls permanently vulnerable.

```mermaid
flowchart TD
  accTitle: Small-business Exchange checklist
  accDescr: Ask whether any Exchange server exists, including leftovers from a Microsoft 365 migration. If so, pick a migration date to Exchange Online or Exchange Server SE. If it is only a hybrid management server, check whether it is still needed, and if so run a supported version. Reduce exposure until the move and keep backups and an incident plan.
  Q{"Is there an Exchange server anywhere, including a leftover one?"}
  Q -->|"no"| OK["Nothing to do; stay on Exchange Online or SE"]
  Q -->|"yes"| V{"Is it Exchange 2016 or 2019?"}
  V -->|"no, SE"| P["Keep it patched"]
  V -->|"yes"| H{"Only a hybrid management server?"}
  H -->|"yes"| N{"Still needed?"}
  N -->|"no"| R["Decommission it"]
  N -->|"yes"| M["Move it to a supported version (SE)"]
  H -->|"no, serves mail"| D["Pick a migration date: Exchange Online or SE, in writing"]
  D --> X["Until then: limit internet exposure, watch closely, keep backups and an incident plan"]
```

*Figure 3. The checklist in this section as a decision tree.*

## Sources

- [@technewsforsmes reel](https://www.instagram.com/reel/DgHRCSIg2WK/), posted November 24, 2026
- Microsoft Exchange Team, [Released: November 2026 Exchange Server Security Updates](https://techcommunity.microsoft.com/blog/exchange/released-november-2026-exchange-server-security-updates/4570368), November 10, 2026
- Microsoft, [KB5133453: Security update for Exchange Server SE RTM](https://support.microsoft.com/en-us/servicing/exchange/server/update/2026/5133453), November 10, 2026
- Microsoft Exchange Team, [Announcing Period 2 Exchange 2016/2019 ESU program](https://techcommunity.microsoft.com/blog/exchange/announcing-period-2-exchange-20162019-extended-security-update-esu-program/4511603) (updated October 13, 2026)
- Microsoft Security Response Center, [CVE-2026-118207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118207)
- CISA, [Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) (version 2026.11.27)
- Ars Technica, [Three small failures combined to take down Microsoft 365](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/)
