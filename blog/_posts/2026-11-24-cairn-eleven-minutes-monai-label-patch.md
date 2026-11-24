---
layout: post
title: "Eleven Minutes to a File Write: Amazon's Cairn Report and the MONAI Label Patch That Shipped"
date: 2026-11-24 08:47:06 +0000
tags: [ai-security, cve, cisa-kev, vulnerability-management]
description: "What Amazon's report on AI pentest agents showed (mostly failure, one fast success), plus the MONAI Label fixes and KEV listing since."
source_reel: https://www.instagram.com/reel/DgHj1R6j2av/
source_creator: "@frameby_me_"
sources:
  - https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/
  - https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94
  - https://github.com/Project-MONAI/MONAILabel/releases
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
figures: 3
---
Credit: this post was prompted by [@frameby_me_](https://www.instagram.com/frameby_me_/) (AI Reels • Tech Trends)'s reel, [instagram.com/reel/DgHj1R6j2av](https://www.instagram.com/reel/DgHj1R6j2av/), posted November 24, 2026. Its caption notes "AI-generated visuals + voiceover." The core of it is real and important: AI agents found and used a previously unknown flaw on their own. But the opening line compresses the timeline. And its closing claim — "fix exists, no patched release yet" — was already out of date when it was posted. This post sets out what Amazon reported and what defenders should do now. It deliberately leaves out any exploitation detail.

## What happened

On November 20, 2026, Amazon Threat Intelligence published "Chinese-nexus actor's Cairn AI agents found a zero-day on their own" ([AWS Security Blog](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).

```mermaid
flowchart LR
  accTitle: Cairn report and MONAI Label patch timeline
  accDescr: Amazon found an unauthenticated Cairn server on September 10. MONAI Label published an advisory on November 18. Amazon published its report on November 20. Version 0.8.6 was released on November 21 Pacific. CISA added the CVE to the KEV catalog on November 23. Versions 0.8.7 and 0.8.8 shipped on November 25 UTC.
  A["Sep 10: Amazon finds an open Cairn server"] --> B["Nov 18: MONAI Label advisory GHSA-qc22-rmgc-vg94"] --> C["Nov 20: Amazon publishes its report"] --> D["Nov 21 (PT): 0.8.6 released"] --> E["Nov 23: CISA KEV adds CVE-2026-133968"] --> F["Nov 25 (UTC): 0.8.7 and 0.8.8 released"]
```

*Figure 1. Sources: [AWS Security Blog](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/), the [GitHub advisory](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94), the [MONAI Label releases](https://github.com/Project-MONAI/MONAILabel/releases) and [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).*

On September 10, Amazon found "a server with a publicly hosted instance of Cairn, an open-source autonomous AI penetration-testing framework, running without authentication." Because it was left open, "the operational history of the platform was visible to anyone on the internet, including project configurations, actor prompts, and AI output." That's the only reason we know the timeline in such detail.

The operator gave the agents target IP addresses and "variations of the goal to 'obtain shell access.'" The agents then "planned, executed, and adjusted their approach as they learned, without the operator choosing each next step."

Amazon "assesses with moderate confidence that this is a Chinese-nexus threat actor." It bases that on Simplified Chinese prompts, China Standard Time timestamps, and the targeting of universities "likely of strategic interest to China."

## Mostly failure, then one success

The reel is right that the failures matter.

![Log-scale bar chart: agents spent about 16 hours and 148 actions failing against a hardened university Redis database, versus about 11 minutes to go from mapping an exposed medical imaging app's API to an arbitrary file write.](../assets/cairn-eleven-minutes-monai-label-patch/agent-time.svg)

*Figure 2. Agent time on two operations. Source: Amazon Threat Intelligence, [AWS Security Blog, 20 November 2026](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/) ("roughly 16 hours and 148 sequential actions"; "about 11 minutes"). The 11 minutes ended at a file write; root access came in a later session.*

- **About 16 hours, failed.** Against a university Redis database, the agents spent "roughly 16 hours and 148 sequential actions" working through known techniques. None worked.
- **More than 30,000 credential combinations, failed.** In another operation, the agents built a list of about 80 real usernames from public university sources. They "tested more than 30,000 credential combinations" against remote login and several other services across the university network. "They never found a working login."

The reel's "30,000 passwords tried on another" is shorthand: these were username-and-password combinations across several systems, not one server.

**The exception: a medical imaging application.** The agents mapped the application's API and found a path-traversal flaw. "In about 11 minutes, the agents went from mapping the application's API to arbitrarily writing files on the server." Then: "In a later session, the agents used the same vulnerability" to get a reverse shell running as root. Amazon "assesses with high confidence that it was a zero-day."

## What the reel got wrong

**"11 minutes later, it owned a university server."** Not quite. The 11 minutes ran from mapping the API to an arbitrary file write. Root access came in a later session. The caption is more careful than the voiceover. A file write in 11 minutes is alarming enough without the compression.

**"Fix exists, no patched release yet."** Stale. The application is MONAI Label, an open-source tool for annotating medical images. Its maintainers published advisory GHSA-qc22-rmgc-vg94 on November 18. It covers path traversal in datastore upload endpoints, rated critical, affecting versions up to and including 0.8.5 and patched in 0.8.6 ([GitHub advisory](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)). Version 0.8.6 was released on November 22 at 01:29 UTC ([MONAI Label releases](https://github.com/Project-MONAI/MONAILabel/releases)). That's November 21, 5:29 p.m. Pacific — before the reel went up. The CVE is CVE-2026-133968. The CVSS 9.8 rating comes from an earlier check; the GitHub API didn't return a score when I re-checked.

## Live update since the reel

Two more things have happened since November 24:

- **CISA added CVE-2026-133968 to its Known Exploited Vulnerabilities catalogue on November 23**, with a federal due date of November 26 ([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)).
- **MONAI Label shipped two more security releases on November 25 (UTC).** Version 0.8.7 fixes, among other issues, "remote code execution through a client-supplied `bundle_path`." Version 0.8.8 fixes "remote code execution through request values in bundle inference and training." Both are rated critical. The maintainers say "all MONAI Label server deployments should upgrade" ([MONAI Label releases](https://github.com/Project-MONAI/MONAILabel/releases)). Upgrading to 0.8.6 alone is no longer enough.

## What it means

Amazon's framing is the right one: "An agent that discovers and exploits a zero-day in minutes completes its activity faster than many security operations centers can manually triage an alert." And the failed agents "ran continuously for 16 hours without breaks, sleep, or working-hour constraints."

The other lesson is quieter. The agents failed against properly secured systems and succeeded against an exposed tool whose authentication was off. MONAI Label's advisory notes: "Authentication is disabled by default (`MONAI_LABEL_AUTH_ENABLE=False`), so in the default configuration any network client that can reach the server can exploit this." Research and clinical tools often get stood up quickly and left reachable. Agents find them.

## Defensive takeaway

**If you run MONAI Label:**

```mermaid
flowchart LR
  accTitle: MONAI Label upgrade path
  accDescr: Versions up to and including 0.8.5 are affected by the path traversal. Version 0.8.6 patches it. Versions 0.8.7 and 0.8.8 fix further remote code execution flaws, so the target is 0.8.8 or later.
  V0["0.8.5 and earlier: path traversal (CVE-2026-133968)"] --> V6["0.8.6: path traversal fixed"] --> V7["0.8.7: RCE via client-supplied bundle_path fixed"] --> V8["0.8.8: RCE via request values in bundle inference and training fixed"]
  V8 --> T["Target: latest release, auth on, not exposed, not run as root"]
```

*Figure 3. Upgrading to 0.8.6 alone is no longer enough (as of 29 November 2026, per the MONAI Label release notes).*

1. **Upgrade to the latest release (0.8.8 as of November 29, 2026).** Update the Python client and 3D Slicer plugin too, as the 0.8.8 notes advise.
2. **Don't expose it to untrusted networks.** The advisory lists this as a workaround.
3. **Turn on authentication** and don't grant the annotator role to untrusted users.
4. **Run it unprivileged.** The root shell in Amazon's report was only possible because the process ran as root.
5. **Check for compromise.** If a server was exposed while running 0.8.5 or earlier, review it for unexpected files and processes. CISA's catalogue entry calls for forensic triage.

**For every security team:**

6. **Plan for agent tempo.** Amazon recommends prioritising "high-confidence detections that trigger automated response, with humans overseeing outcomes rather than reviewing every individual action."
7. **Inventory research and lab tools.** Universities, hospitals and R&D teams are full of internet-reachable services nobody thinks of as production.
8. **Harden the basics.** The agents failed against secured Redis and strong credentials. Default-off authentication is what let them in.

## Sources

- [@frameby_me_ reel](https://www.instagram.com/reel/DgHj1R6j2av/), posted November 24, 2026
- Amazon Threat Intelligence, [Chinese-nexus actor's Cairn AI agents found a zero-day on their own](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/), AWS Security Blog, November 20, 2026
- Project MONAI, [GHSA-qc22-rmgc-vg94: Path traversal in datastore upload endpoints](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94), November 18, 2026
- Project MONAI, [MONAI Label releases](https://github.com/Project-MONAI/MONAILabel/releases) (0.8.6, November 22 UTC; 0.8.7 and 0.8.8, November 25 UTC)
- CISA, [Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) (CVE-2026-133968 added November 23, 2026)
