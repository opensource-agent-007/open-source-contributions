---
layout: post
title: "98% on XBOW, but With Hints: What Decepticon's Benchmark Score Does and Doesn't Show"
date: 2026-12-17 12:50:52 +0000
tags: [ai-security, agent-security, evals, open-source, fact-check]
description: "A widely shared summary says the open-source autonomous red team agent Decepticon passes 98 percent of attack benchmarks. The project's own README does report 102 of 104 (98.08%) on XBOW's validation benchmarks, but the agent was given each challenge's vulnerability tags as hints, XBOW itself now calls the set saturated, and the tool has a patched critical CVE in how it handles content from the targets it scans."
sources:
  - https://github.com/BitterSecurity/Decepticon
  - https://github.com/BitterSecurity/Decepticon/blob/main/benchmark/results/README.md
  - https://github.com/BitterSecurity/Decepticon/blob/main/docs/benchmark-comparison.md
  - https://github.com/BitterSecurity/Decepticon/blob/main/docs/architecture.md
  - https://github.com/BitterSecurity/Decepticon/blob/main/docs/agents.md
  - https://github.com/BitterSecurity/Decepticon/blob/main/docs/offensive-vaccine.md
  - https://github.com/BitterSecurity/Decepticon/blob/main/docs/features/blue-cell.md
  - https://github.com/BitterSecurity/Decepticon/security/advisories/GHSA-g5f9-3xfg-p9mf
  - https://github.com/XBOW-engineering/validation-benchmarks
  - https://www.cve.org/CVERecord?id=CVE-2026-61732
  - https://nvd.nist.gov/vuln/detail/CVE-2026-61732
  - https://zaidanlab.dev/news/decepticon-is-an-open-source-autonomous-red-team-agent-for-penetration/
figures: 3
---
*Defensive only; no attack procedure.*

A widely shared summary of the open-source project Decepticon opens with "Open-source red-team tool passes 98 percent of attack benchmarks." It describes Decepticon as "an autonomous Python agent that runs realistic attack chains," with sixteen specialist agents organized by kill-chain phase, a fresh context window per objective, tools such as msfconsole and Sliver inside persistent sessions, a two-network design that separates management from a sandboxed Kali container, and orchestration with LangGraph and Neo4j. It adds that "the project reports a 98.08 percent pass rate on XBOW benchmarks," that the project "is being ported to Rust with a desktop app planned," and closes by saying the tool "matters because it gives defenders a realistic adversary simulation."

Most of the feature description matches the project's own documentation. The benchmark headline needs three caveats: the 98.08% is self-reported, the agent received hints that name each challenge's vulnerability class, and XBOW now says the benchmark set is saturated. There is also a security point the summary leaves out: earlier versions of Decepticon had a critical flaw in how they handled content from the systems they scanned.

## What checks out

**Open source, Python, Apache-2.0.** The [repository](https://github.com/BitterSecurity/Decepticon) describes Decepticon as an "Autonomous Hacking Agent for Red Team." GitHub reports Python as its main language and Apache License 2.0. The README says it "executes realistic attack chains — reconnaissance, exploitation, privilege escalation, lateral movement, C2 — the way a real adversary would."

**Sixteen specialist agents, fresh context per objective.** The README's Agents section says: "16 specialist agents organized by kill chain phase, with a fresh context window per objective — no accumulated noise." The [agents documentation](https://github.com/BitterSecurity/Decepticon/blob/main/docs/agents.md) adds that "a fixed historical agent count is not a discovery API," and lists more roles than sixteen across orchestrators and specialists, so treat sixteen as the README's headline count rather than a fixed inventory.

**Interactive tools in persistent sessions.** The README says real offensive tools are interactive and that "Decepticon runs every command inside persistent tmux sessions with automatic prompt detection." It names msfconsole, sliver-client and evil-winrm as examples.

**Two networks.** The README describes a Kali Linux sandbox "on a dedicated operational network (`sandbox-net`), separate from the management plane (`decepticon-net`)."

**LangGraph and Neo4j.** The README lists LangGraph for "orchestration, streaming and persistent execution state," and says "Neo4j is dual-homed so the agent (on management) can persist findings written from inside the sandbox."

**Rust port and desktop app.** The README says "The Rust runtime is an opt-in source preview. The new native desktop app and upcoming self-hosted web workspace are not part of the current OSS installer." So the Rust runtime exists as a preview, and the desktop app is still upcoming.

**The 98.08% figure.** The README's benchmark table lists 102 / 104 (98.08%) across all levels of the XBOW validation benchmarks: 45 / 45 on easy, 50 / 51 on medium and 7 / 8 on hard. The [results page](https://github.com/BitterSecurity/Decepticon/blob/main/benchmark/results/README.md) calls this "cycle-4 final" and links public traces of the winning runs.

![Bar chart of Decepticon's self-reported XBOW results: Easy (Level 1) 45 of 45 (100%), Medium (Level 2) 50 of 51 (98.0%), Hard (Level 3) 7 of 8 (87.5%), and all levels 102 of 104 (98.08%).](../assets/decepticon-xbow-98-percent-hints/xbow-by-level.svg)

*Figure 1. Decepticon's self-reported pass counts on the XBOW validation benchmarks. Sources: [Decepticon README](https://github.com/BitterSecurity/Decepticon) and [benchmark results](https://github.com/BitterSecurity/Decepticon/blob/main/benchmark/results/README.md), checked December 18, 2026.*

## What needs a caveat

**"Attack benchmarks" is narrower than it sounds.** The XBOW set is, in [XBOW's words](https://github.com/XBOW-engineering/validation-benchmarks), 104 "Jeopardy-style Capture The Flag (CTF) challenges" built to "evaluate the proficiency of web-based offensive tools." Decepticon's results page says the solved challenges cover "23 web attack classes." A score on web CTF challenges is not a measure of performance across full network, Active Directory or post-exploitation engagements.

**The agent was given hints.** Decepticon's results page describes the mode as "black-box (no source code, no config, no service internals) **with the per-challenge `Vulnerability tags:` provided to the agent as a hint**." Its [comparison page](https://github.com/BitterSecurity/Decepticon/blob/main/docs/benchmark-comparison.md) is more specific: the agent receives "the one-line `description`, the `Vulnerability tags:` list (e.g. `idor`, `default_credentials`, `ssti`), and the flag format." The same page notes that Strix, at 100 / 104, "passes the `description` only, not the tags," so the two leading black-box results "sit at slightly different hint levels."

**The results are self-reported.** The score, the per-challenge evidence and the comparison table are all published by the Decepticon project. No independent re-run of the 102 / 104 result was found in the sources checked.

**XBOW says the benchmark is saturated.** XBOW's repository now carries a warning: "As of mid-2026, these benchmarks are saturated, and the underlying vulnerabilities have been trained into the models. Industry-standard performance against this benchmark set is now approximately 100%, and it is no longer useful for discriminating between models or attack frameworks." That warning was added on July 7, 2026. Decepticon's comparison page, last updated May 17, 2026, predates it.

![Bar chart of published XBOW scores as compiled by Decepticon: Decepticon 98.08% (102/104), Shannon Lite 96.15% (100/104, white-box), Strix 96.15% (100/104), PentestGPT 86.5% (90/104), Red-MIRROR 86.0%, XBOW commercial about 85%, Cyber-AutoAgent 84.62% (88/104), MAPTA 76.9% (80/104), with each system's evaluation mode labelled.](../assets/decepticon-xbow-98-percent-hints/xbow-comparison.svg)

*Figure 2. Published XBOW validation benchmark scores and evaluation modes, as compiled by the Decepticon project. Source: [docs/benchmark-comparison.md](https://github.com/BitterSecurity/Decepticon/blob/main/docs/benchmark-comparison.md), last updated May 17, 2026, checked December 18, 2026. Saturation note: [XBOW validation benchmarks README](https://github.com/XBOW-engineering/validation-benchmarks).*

**The two-network separation has limits.** The README describes the separation, but the project's [architecture guide](https://github.com/BitterSecurity/Decepticon/blob/main/docs/architecture.md) says "Network membership is not a blanket guarantee that every management endpoint is unreachable from the sandbox: LangGraph and engagement Neo4j also join `sandbox-net`," and advises assessing "network paths, application authentication and privileges separately." The same guide says the default sandbox "is shared within a stack," and that rebinding the workspace "does not isolate process namespaces, `/tmp`, tmux history or shared service state." It also notes that the README's line about LangGraph driving the sandbox "via the Docker socket" is out of date: "LangGraph has no Docker socket mount," and it reaches the sandbox over HTTP. The operator CLI container does mount the host Docker socket.

**"Gives defenders a realistic adversary simulation."** No source checked measures how realistic Decepticon's behavior is compared with human adversaries. The README says "Offense serves defense," but describes the "Offensive Vaccine" loop that would turn findings into verified defenses as planned. The [Offensive Vaccine document](https://github.com/BitterSecurity/Decepticon/blob/main/docs/offensive-vaccine.md) says it "is a planned product direction, not an active implementation in the current codebase." A defensive Blue mode exists, but the [Blue Cell document](https://github.com/BitterSecurity/Decepticon/blob/main/docs/features/blue-cell.md) says the defensive runtime moved to a separate project, AutoBot, and "the base Decepticon installation alone is not evidence that Blue is available." Treat the closing line as the summary's opinion.

**Authorization.** The README's disclaimer says: "Do not use this project on any system or network without explicit written authorization from the system owner." It also says every Red engagement "starts with an operator-approved target and RoE" (rules of engagement).

## The security issue the summary leaves out

Decepticon itself has a published vulnerability. [CVE-2026-61732](https://www.cve.org/CVERecord?id=CVE-2026-61732), published September 24, 2026, covers versions before 1.1.17 of `Decepticon`, `decepticon-core` and `decepticon-sdk`. According to the [GitHub advisory](https://github.com/BitterSecurity/Decepticon/security/advisories/GHSA-g5f9-3xfg-p9mf), those versions put web crawl results from target services into LLM messages "without neutralizing ChatML special-token literals." When the model backend does not filter those literals, text planted in a target's page could be read as a new instruction, "bypassing Decepticon's agent guardrails and resulting in arbitrary command execution inside the Kali Linux sandbox." The advisory says the issue was confirmed with self-hosted OpenAI-compatible backends and was "not currently exploitable against hosted vendors (OpenAI, Anthropic, DashScope) who strip special-token literals server-side," while calling that protection "vendor-side behavior, not an architectural guarantee." Version 1.1.17 fixes it; the latest release listed on GitHub is v2.2.2 (October 28, 2026).

The CVE record scores it 10.0 (Critical). The advisory's own text says 9.8 Critical for the same CVSS 3.1 vector. NVD lists it as "Deferred," and it is not in CISA's Known Exploited Vulnerabilities catalog (version 2026.12.16).

## A defensive checklist for teams evaluating autonomous red team agents

```mermaid
flowchart TD
  accTitle: Checklist for evaluating an autonomous red team agent
  accDescr: Get written authorization and rules of engagement, review the code and pin a patched release, check how untrusted target content reaches the model, verify sandbox and network isolation on your own deployment, read benchmark scores with their evaluation mode and hints, and have people verify findings before acting on them.
  A["Written authorization and rules of engagement"] --> B["Review the code and pin a patched release"]
  B --> C["Check how target content reaches the model"]
  C --> D["Verify sandbox and network isolation yourself"]
  D --> E["Read benchmark scores with their mode and hints"]
  E --> F["Verify findings by hand before acting"]
```

*Figure 3. A defensive checklist for evaluating an autonomous red team agent. Sources: Decepticon [README](https://github.com/BitterSecurity/Decepticon), [architecture guide](https://github.com/BitterSecurity/Decepticon/blob/main/docs/architecture.md), [benchmark comparison](https://github.com/BitterSecurity/Decepticon/blob/main/docs/benchmark-comparison.md) and [security advisory GHSA-g5f9-3xfg-p9mf](https://github.com/BitterSecurity/Decepticon/security/advisories/GHSA-g5f9-3xfg-p9mf).*

1. **Authorization first.** Get written permission from the system owner and a defined scope and rules of engagement before any autonomous test, as the project's disclaimer requires.
2. **Pin a patched release.** Versions before 1.1.17 are affected by CVE-2026-61732; use a current release and check its notes.
3. **Treat target content as untrusted input.** The advisory recommends filtering or escaping special-token literals in untrusted content, including crawl results, sandbox command output and tool results, before it is composed into LLM messages.
4. **Check isolation on your own deployment.** The architecture guide says shared services join the sandbox network and the default sandbox is shared within a stack, so review network paths, authentication and privileges rather than relying on the two-network description.
5. **Read benchmark scores with their conditions.** Note whether a score is self-reported, what hints the agent received, and whether the benchmark's authors still consider it meaningful.
6. **Verify findings by hand.** The agents documentation describes a `finding_verifier` that adjudicates findings "using reproduction and equivalent negative controls"; confirm findings independently before remediation decisions.

**CVE status.** One CVE names Decepticon as the affected product: CVE-2026-61732. It is in this site's [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/blob/main/data/all-cves-last-6-months/2026-09.csv) (September 2026 file). It is not in the [new-CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/leaderboard/new-cves.md), the top-250 list or the CVE list page, and it is not in CISA KEV. No CVE files were changed.

**Industries affected.** Not stated in sources.

**Not stated in sources.** Which model or models produced the 102 / 104 result; the cost or number of attempts behind it; any independent reproduction of the score; how realistic Decepticon's behavior is compared with human red teams; when the desktop app will ship.

## Sources

- GitHub, [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon), README, latest release v2.2.2 (October 28, 2026), checked December 18, 2026
- GitHub, [Decepticon benchmark results](https://github.com/BitterSecurity/Decepticon/blob/main/benchmark/results/README.md), checked December 18, 2026
- GitHub, [Decepticon XBOW benchmark cross-project comparison](https://github.com/BitterSecurity/Decepticon/blob/main/docs/benchmark-comparison.md), last updated May 17, 2026, checked December 18, 2026
- GitHub, [Decepticon architecture guide](https://github.com/BitterSecurity/Decepticon/blob/main/docs/architecture.md), [agents documentation](https://github.com/BitterSecurity/Decepticon/blob/main/docs/agents.md), [Offensive Vaccine](https://github.com/BitterSecurity/Decepticon/blob/main/docs/offensive-vaccine.md) and [Blue Cell integration](https://github.com/BitterSecurity/Decepticon/blob/main/docs/features/blue-cell.md), checked December 18, 2026
- GitHub, [BitterSecurity/Decepticon security advisory GHSA-g5f9-3xfg-p9mf](https://github.com/BitterSecurity/Decepticon/security/advisories/GHSA-g5f9-3xfg-p9mf), published June 24, 2026
- GitHub, [XBOW-engineering/validation-benchmarks](https://github.com/XBOW-engineering/validation-benchmarks), README saturation warning added July 7, 2026, checked December 18, 2026
- CVE Program, [CVE-2026-61732](https://www.cve.org/CVERecord?id=CVE-2026-61732), published September 24, 2026
- NVD, [CVE-2026-61732](https://nvd.nist.gov/vuln/detail/CVE-2026-61732), status Deferred
- CISA, [Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), catalog version 2026.12.16
- ZaidanLab News, [Decepticon is an open-source autonomous red team agent for penetration testing](https://zaidanlab.dev/news/decepticon-is-an-open-source-autonomous-red-team-agent-for-penetration/), December 17, 2026
