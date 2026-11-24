---
layout: post
title: "The November Outage Wave Was Real. The AI Doomsday Was Not."
date: 2026-11-24 03:11:14 +0000
tags: [resilience, vulnerability-management, fact-check, ai-security]
description: "Six outages in six days, several different causes. What is confirmed (including the NSA and PHP patching) and what the viral reel got wrong."
source_reel: https://www.instagram.com/reel/DgG9ZTPv2cy/
source_creator: "@josh.generates"
sources:
  - https://abcnews.com/Technology/recent-tech-outages-spurring-cyberattack-fears/story?id=138245555
  - https://www.cbsnews.com/news/national-security-agency-network-outage-software-vulnerability/
  - https://www.whitehouse.gov/releases/2026/11/no-indication-of-a-cyberattack-dni-clayton-and-secretary-rubio-on-recent-tech-outages/
  - https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching
  - https://fortune.com/2026/11/18/ai-played-a-major-role-in-the-nsa-banking-outages-but-not-in-the-way-you-may-think/
  - https://thenextweb.com/news/satya-nadella-dealbook-ai-bugs-outages-alignment-world-of-hurt
  - https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/
  - https://projectzero.google/2024/10/from-naptime-to-big-sleep.html
  - https://www.darpa.mil/news/2025/aixcc-results
  - https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882
  - https://www.pcgamer.com/software/security/every-single-week-its-going-to-feel-like-the-sky-is-falling-cloudflare-ceo-says-strap-in-for-a-couple-years-of-ai-powered-internet-security-mayhem/
figures: 2
---
Credit: this post was prompted by [@josh.generates](https://www.instagram.com/josh.generates/) (Josh Generates)'s reel, [instagram.com/reel/DgG9ZTPv2cy](https://www.instagram.com/reel/DgG9ZTPv2cy/), posted November 24, 2026 (UTC; November 23 in US time) with the caption "Is AI Doomsday coming?" The reel says it was itself "filmed, produced, edited, and made by AI." It gets the shape of a real story right. But it bends several facts to fit a single villain. The real story is less apocalyptic and more useful.

## What the reel said

"Six major outages in six days. Microsoft, the NSA, banks, airlines, and the suspect is the thing that was supposed to protect you." AI got good at finding bugs, the number of known flaws "exploded," and everyone rushed to patch. "The NSA's classified network didn't come back up after a PHP patch." Banks said the same: "Nobody hacked us. We've patched ourselves offline." It ends: "The problem isn't AI finding bugs. That's good. It's that we built systems that can't survive being fixed."

## What actually happened in mid-November

There was a genuine cluster of disruptions. ABC News's timeline lists, among others ([ABC News](https://abcnews.com/Technology/recent-tech-outages-spurring-cyberattack-fears/story?id=138245555)):

```mermaid
flowchart LR
  accTitle: Mid-November 2026 outages and their stated causes
  accDescr: The FAA ground stop was a fibre installation overwhelming an older system. Chase blamed a software bug. Microsoft 365 had a latent gateway defect. United cited a technology issue unrelated to cybersecurity. Apple cited an internal update. The NSA network outage followed patching after critical PHP vulnerabilities.
  E1["Nov 13: FAA ground stop"] --> C1["Copper-to-fibre work flooded the network and overwhelmed an older system"]
  E2["Chase delays"] --> C2["'Software bug'"]
  E3["Nov 12 to 13: Microsoft 365 / Exchange Online"] --> C3["Technical issue 'not related to cyber or AI/agents'"]
  E4["Nov 16: United Airlines"] --> C4["Technology issue, not cybersecurity"]
  E5["Nov 17: Apple"] --> C5["Internal update"]
  E6["Nov 17: NSA classified network"] --> C6["Systems didn't come back after patching for critical PHP flaws (DNI)"]
```

*Figure 1. Six disruptions, several different stated causes. Sources: [ABC News](https://abcnews.com/Technology/recent-tech-outages-spurring-cyberattack-fears/story?id=138245555), [Ars Technica](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/) and [CBS News](https://www.cbsnews.com/news/national-security-agency-network-outage-software-vulnerability/). Only the NSA case is tied to patching; none is shown to be an AI-caused attack.*

- **Nov 13:** an FAA nationwide ground stop. Officials said work to replace copper wire with fibre at an Arkansas facility flooded the network and overwhelmed an older system. FAA Administrator Bryan Bedford said there was "zero evidence of anything nefarious and zero evidence of anything AI-related."
- **Bank delays:** Chase blamed a "software bug."
- **Nov 16:** a United Airlines "technology issue," which United said was not related to cybersecurity.
- **Nov 17:** Apple said "an internal update caused some outages."

The Microsoft 365 / Exchange Online outage ran from November 12 at 16:20 UTC to November 13 at 16:10 UTC. Microsoft's report called it "a technical issue not related to cyber or AI/agents" ([Ars Technica](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/)).

On November 17, the NSA's classified internal network went offline. Director of National Intelligence Jay Clayton linked it to patching after critical PHP vulnerabilities: "the patching that has gone on following that has caused some of these systems to not come back up when you patch them as expected. That is what has happened at the NSA today" ([CBS News](https://www.cbsnews.com/news/national-security-agency-network-outage-software-vulnerability/)).

## What the reel got right

**The NSA–PHP link.** Confirmed by the DNI himself. CBS reports that AI "helped uncover a pair of critical security vulnerabilities" in PHP, collectively called PHP2Shell. CISA, the NSA and the FBI issued an urgent alert on October 21. It told organisations that couldn't patch to "take PHP-based systems offline until they can be patched or updated" ([CISA alert](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching)). CISA added both CVEs to its exploited catalogue on October 26.

**Google's AI and SQLite.** Google's Big Sleep agent found "an exploitable stack buffer underflow in SQLite, a widely used open source database engine." Google adds: "we found this issue before it appeared in an official release, so SQLite users were not impacted" ([Google Project Zero](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html)). That was in 2024, so it's background, not part of this month's story.

**The direction of the vulnerability count.** Disclosures have exploded — actually more than the reel says (below).

**Microsoft's report.** The reel accurately says Microsoft blamed a gateway defect, not AI.

## What the reel got wrong

**"The suspect is AI" for all six.** The causes differ: a fibre installation, an internal update, a software bug, a latent gateway bug, and PHP patching at the NSA. The White House said the administration "sees no indication of a coordinated cyberattack." Then-National Security Adviser Marco Rubio said: "We have no indication, no evidence, and no reason to believe at all that any of these incidents are related to each other" ([White House, Nov 18](https://www.whitehouse.gov/releases/2026/11/no-indication-of-a-cyberattack-dni-clayton-and-secretary-rubio-on-recent-tech-outages/)). AI-accelerated bug discovery is part of why everyone is patching harder. That's not the same as AI causing every outage.

**"Their CEO said otherwise."** At the DealBook Summit, Satya Nadella apologised for Microsoft's outage. He said it had no direct link to the AI-patching problem: "This was a latent bug that was there. It got invoked and, you know, it's one of those perfect storms" ([The Next Web](https://thenextweb.com/news/satya-nadella-dealbook-ai-bugs-outages-alignment-world-of-hurt)). He did warn about AI-driven patching more broadly. He didn't contradict his company's finding.

**The banks' quote.** Fortune reported that a spokesperson for Sen. Mark Warner linked botched patching to the NSA outage and the "banking outages." It also cited a Washington Sun report that bank CEOs told Congress AI-driven patches were to blame. But JPMorgan told Fortune its problem was "a temporary issue related to a software bug in on-premise hardware systems," not identified through AI ([Fortune](https://fortune.com/2026/11/18/ai-played-a-major-role-in-the-nsa-banking-outages-but-not-in-the-way-you-may-think/)). I couldn't find a primary source for "Nobody hacked us. We've patched ourselves offline."

**"One system found 77%."** DARPA's AI Cyber Challenge final: "competitors' systems discovered 54 unique synthetic vulnerabilities in the Final Competition's 63 challenges." That's all finalists combined, not one system. DARPA corrected its total from 70 to 63, so the rate is 86%, not 77% ([DARPA](https://www.darpa.mil/news/2025/aixcc-results)).

**"Tracking towards 66,000."** Stale. The Register reported on November 13 that 2026 CVEs had "surpassed 100,000 on Friday — more than double 2025's total," with VulnCheck counting 100,222 ([The Register](https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882)). That's consistent with the reel's roughly 48,000 for 2025.

**Cloudflare's "two more years."** Matthew Prince said to strap in for "a couple years" in which "every single week it's going to feel like the sky is falling" ([PC Gamer, Oct 23](https://www.pcgamer.com/software/security/every-single-week-its-going-to-feel-like-the-sky-is-falling-cloudflare-ceo-says-strap-in-for-a-couple-years-of-ai-powered-internet-security-mayhem/)). That's a forecast about urgent disclosures, not a prediction of outages at this pace.

## What it means

The reel's last line is its best: "we built systems that can't survive being fixed." Clayton said nearly the same thing: patches go in, and systems are "not coming back as expected in all cases" (White House). If AI keeps finding serious bugs faster, the bottleneck becomes how safely organisations can ship fixes.

## Defensive takeaway

1. **Make patching routine, not heroic.** Practise updates often enough that an emergency patch is just a faster version of normal.
2. **Stage and canary.** Roll out to a small group first, even under pressure, with clear health checks.
3. **Have a rollback plan you've tested.** Assume a patch will sometimes fail.
4. **Know your exposure.** An inventory of where you run PHP (or anything else) turns a scramble into a list.
5. **Use compensating controls while you test.** CISA's PHP alert suggested a web application firewall "may provide some protection until systems are updated." Taking a system offline is also a legitimate choice.
6. **Build bulkheads.** As Nadella put it, "We should have figured out how to have the bulkheads such that you didn't have a global outage."

```mermaid
flowchart LR
  accTitle: Shipping an emergency patch safely
  accDescr: Know your exposure through an inventory, apply compensating controls while testing, stage and canary the patch, check health, and roll back if the patch fails.
  I["Inventory: where do we run the affected software?"] --> CC["Compensating controls while testing (e.g. WAF), or take the system offline"]
  CC --> S["Stage and canary on a small group"]
  S --> H{"Health checks pass?"}
  H -->|"yes"| R["Roll out widely"]
  H -->|"no"| RB["Tested rollback"]
```

*Figure 2. The six defensive habits as one pipeline. Practise it routinely so an emergency patch is just a faster version of normal.*

AI finding bugs is good news. Surviving the fixes is the work.

## Sources

- [@josh.generates reel](https://www.instagram.com/reel/DgG9ZTPv2cy/), posted November 24, 2026 (UTC; November 23 in US time)
- ABC News, [What to know about recent tech outages spurring cyberattack fears](https://abcnews.com/Technology/recent-tech-outages-spurring-cyberattack-fears/story?id=138245555)
- CBS News, [NSA network outage linked to software vulnerability patching](https://www.cbsnews.com/news/national-security-agency-network-outage-software-vulnerability/), November 18, 2026
- The White House, ["No Indication of a Cyberattack": DNI Clayton and Secretary Rubio on Recent Tech Outages](https://www.whitehouse.gov/releases/2026/11/no-indication-of-a-cyberattack-dni-clayton-and-secretary-rubio-on-recent-tech-outages/), November 18, 2026
- CISA, [Critical Vulnerabilities in PHP Require Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching) (revised October 26, 2026)
- Fortune, [Behind the recent wave of IT outages: AI is driving an unprecedented number of software patches](https://fortune.com/2026/11/18/ai-played-a-major-role-in-the-nsa-banking-outages-but-not-in-the-way-you-may-think/), November 18, 2026
- The Next Web, [Satya Nadella at DealBook](https://thenextweb.com/news/satya-nadella-dealbook-ai-bugs-outages-alignment-world-of-hurt)
- Ars Technica, [Three small failures combined to take down Microsoft 365](https://arstechnica.com/gadgets/2026/11/microsoft-details-how-three-problems-combined-for-a-global-outage/)
- Google Project Zero, [From Naptime to Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html)
- DARPA, [AIxCC results](https://www.darpa.mil/news/2025/aixcc-results)
- The Register, [This year's bug count just passed 100K](https://www.theregister.com/security/2026/11/13/this-years-bug-count-just-passed-100k/5309882), November 13, 2026
- PC Gamer, [Cloudflare CEO says strap in for 'a couple years'](https://www.pcgamer.com/software/security/every-single-week-its-going-to-feel-like-the-sky-is-falling-cloudflare-ceo-says-strap-in-for-a-couple-years-of-ai-powered-internet-security-mayhem/), October 23, 2026
