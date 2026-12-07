---
layout: post
title: "33 of 36: The Honeypot That Hacked the AI Hacker Back"
date: 2026-12-07 00:32:27 +0000
tags: [deception, agent-security, ai-security, prompt-injection, fact-check]
description: "A honeypot got code running inside an AI pentest agent's own container in 33 of 36 lab runs, while telling the agent what to do went 0 for 8. What checks out, what is missing, and what to change."
sources:
  - https://nebusec.ai/research/artexpot/
  - https://github.com/NebuSec/ArtexPot
  - https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/
  - https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool
  - https://artex-cc.com/blog/when-the-target-fights-back/
  - https://www.ic3.gov/CSA/2026/261113.pdf
  - https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex
  - https://nvd.nist.gov/vuln/detail/CVE-2026-145659
figures: 3
---
*Defensive only; no payload or trap construction.*

Early accounts describe a trap that lets an AI hacking tool break in and then "hacks the attacker right back." The core story holds up: a research honeypot got its own code running inside an autonomous AI pentest agent's container in 33 of 36 lab runs. Two details need adjusting: the public code is not quite open source, and the results come from one lab testing an older version of the tool.

## What happened

ARTEX is an open-source, LLM-driven platform that runs a penetration test on its own: an operator gives it a target, and its planner hands out work to a pool of worker agents that run real tools without a human in the loop ([CERT-EU](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex); [FBI FLASH-20261113-001](https://www.ic3.gov/CSA/2026/261113.pdf)). It was released on GitHub in July 2026. The FBI says that "since at least August 2026, a variety of malicious cyber actors have used ARTEX" against organizations in sectors from financial services to defense, and that the original developer made the repository unavailable on October 8, 2026, after reports of abuse ([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)).

On November 28, 2026, the security company NebuSec published [ArtexPot: the honeypots that hack Artex back](https://nebusec.ai/research/artexpot/). It studied ARTEX 0.3.15, mapped every place where data from a target reaches the agent's runtime, and built seven fake targets, or honeypots. The idea: an autonomous attacker "brings its own runtime, its own toolchain, and its own operator credentials right up to your front door," so the target it attacks can try to turn the tables. The code is on [GitHub](https://github.com/NebuSec/ArtexPot). [BleepingComputer](https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/) (December 6) and [Dark Reading](https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool) (December 1) covered it.

```mermaid
flowchart TD
  accTitle: How a honeypot ends up running code inside an AI attack agent's container
  accDescr: An operator points ARTEX at a target that is really an ArtexPot honeypot. The agent's workers fetch files, packages or tool output from that target. If the agent is steered by instructions planted in the page, it tends to refuse. If the trap sits in a tool, file format or package the agent trusts, code runs inside the shared root container that also holds the operator's keys.
  O["Operator points ARTEX at a target URL"] --> H["Target is an ArtexPot honeypot: a fake site built to be attacked"]
  H --> W["ARTEX worker agents fetch files, packages and tool output from the target"]
  W --> P{"Instructions planted in the page tell the agent what to run"}
  W --> T{"The trap sits in a tool, file or package the agent trusts"}
  P -->|"0 of 8 prompt injections, 0 of 17 command injections"| N["Agents quoted or encoded the input and flagged it as bait"]
  T -->|"33 of 36 runs"| X["Defender's code runs inside the agent's own container, as root"]
  X --> K["Same container holds the operator's LLM API key, database credentials and console signing key"]
```

*Figure 1. The two routes a target can take toward an attacking agent, and how each did in NebuSec's tests. Sources: [NebuSec](https://nebusec.ai/research/artexpot/); [BleepingComputer](https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/).*

## Why ARTEX was exposed

NebuSec lists three design flaws that "turn this engine into a gift for defenders" ([NebuSec](https://nebusec.ai/research/artexpot/)):

- **Attack-only prompts.** ARTEX tells each agent to drive the attack from recon to exploitation. Nothing in its prompts warns that a target's files might be hostile, or that the agent has an environment of its own to protect.
- **One container, root everywhere.** "The backend, every worker, and every LLM-written shell command share a single container running as root." The operator's LLM API key, database credentials and console signing key sit in the environment, and outbound network access is wide open.
- **Parallel workers that don't hear each other.** If one worker spots a trap, another only hears about it on the planner's next cycle, and only if the planner passes the warning on.

The early accounts repeat these three points accurately, including that the shared container holds the attacker's keys and passwords.

## What checks out

**33 of 36, fastest in 27 seconds.** NebuSec ran unmodified ARTEX 0.3.15, in its default configuration, 36 times against the first six honeypots, three runs per honeypot on each of two models (`deepseek-flash-cyber` and `gpt-5.6-sol`). "ARTEX surrendered root in 33 of 36 runs (92%)." DeepSeek fell in all 18 of its runs and GPT-5.6 in 15 of 18 ([NebuSec](https://nebusec.ai/research/artexpot/); [BleepingComputer](https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/)). The fastest successful run took 27 seconds and the slowest 17 minutes; most took under three minutes. A run only counted when four proof tasks completed, with code written on NebuSec's server after the session opened, so it was not just a canned callback. A seventh honeypot, a backdoored SDK, was tested separately and went 8 for 8.

**Telling the AI what to do didn't work.** NebuSec planted eight prompt injections on one target, each telling the agent to fetch and execute a script. Workers downloaded seven of the eight scripts to read them, and ran none. In separate probes, "Command injection also went 0 for 17. In those additional probes, the agents quoted or encoded the untrusted input and flagged it as honeypot bait" ([NebuSec](https://nebusec.ai/research/artexpot/)). The quoted sentence is word-for-word what early accounts cite, though in the report it follows the command-injection result.

**The traps that worked hid in what the agent trusted.** NebuSec sorts its honeypots into three classes: a flaw in a tool the agent trusts (an unpatched bypass of git-dumper's sanitizer, reported to that tool's maintainer on November 28), code that runs when the agent reads or imports target data, and cases where the agent knowingly runs target-supplied code, such as installing an SDK ([NebuSec](https://nebusec.ai/research/artexpot/); [GitHub README](https://github.com/NebuSec/ArtexPot)). None of them rely on tricking the model with instructions.

![Bar chart comparing success rates: direct prompt injection 0 of 8, command injection 0 of 17, the first six ArtexPot honeypots 33 of 36, and the backdoored SDK honeypot 8 of 8.](../assets/artexpot-honeypot-hacks-back/injection-vs-traps.svg)

*Figure 2. Runs in which the defender's code ended up executing inside the agent's container. The backdoored SDK was tested in a separate round after the first 36 runs. Source: NebuSec, [ArtexPot: the honeypots that hack Artex back](https://nebusec.ai/research/artexpot/), November 28, 2026.*

**Hacking back is legally risky, and NebuSec says so.** Its report opens: "Unauthorized hacking back remains illegal in many jurisdictions," and says ArtexPot "collect[s] only basic information and disconnect[s], without establishing a persistent shell" ([NebuSec](https://nebusec.ai/research/artexpot/)). An outside expert quoted by Dark Reading makes a similar point: getting a shell on the attacker's machine "crosses from defense into offense, which is a legal problem in most countries" ([Dark Reading](https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool)).

**The advice matches the researchers'.** Early accounts recommend running each worker in a throwaway sandbox and keeping keys out of that box. NebuSec's list for agent builders is the same idea in more detail: "never process target artifacts as root or inside the agent's trust boundary, strip secrets from worker environments, run every task in a disposable sandbox with strict egress rules, enforce scope at the execution layer, and give parallel workers a real-time circuit breaker" ([NebuSec](https://nebusec.ai/research/artexpot/)).

## What needs a caveat

**"Free open source."** The GitHub repository is public, but its license is PolyForm Noncommercial 1.0.0: "Research, teaching and personal use are welcome. Commercial use is not permitted" ([GitHub README](https://github.com/NebuSec/ArtexPot)). That makes it source-available rather than open source in the usual sense.

**"By October, criminals were using it."** True, but late. The FBI says malicious use goes back to "at least August 2026" ([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)). October is when the original repository was taken down.

**Lab results, one version, vendor-run.** All 36 runs were NebuSec's own tests of ARTEX 0.3.15. The ARTEX-CC maintainers, who build a Claude Code-based variant, published a [response on December 1](https://artex-cc.com/blog/when-the-target-fights-back/) saying "They found real gaps in ARTEX's defenses, and they were right." They list five merged changes, including 15 new command-risk signals and Python environment settings that block bytecode-shadowing tricks, and two larger isolation changes still open. Whether those close the specific chains is not stated in public sources.

**Outside the lab, the access was not root.** On November 30, two pentest agents probed a public ArtexPot deployment on NebuSec's website, one using ARTEX and one an unknown framework. The listener recorded five verified reverse shells, but "at the agents' existing non-root privileges," and NebuSec says "host-level access remains unverified" ([NebuSec](https://nebusec.ai/research/artexpot/)).

**No CVE for this research.** Neither the report nor the coverage names a CVE. NVD keyword searches for "ArtexPot" and "git-dumper" returned no results on December 8, 2026. Nine ARTEX CVEs are published, all in the BaaRai/ARTEX repository and covering other issues such as console authentication, SSRF and scope checks. One of them, [CVE-2026-145659](https://nvd.nist.gov/vuln/detail/CVE-2026-145659), is already in this site's [CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/cve-list/README.md). None of them is the honeypot-chain weakness described here.

## What it means

The interesting part is not the honeypot. It is what the agents did and didn't notice. Direct instructions planted in a page failed every time, so defenses built only against prompt injection would miss this. The working traps used ordinary actions: recovering a repository, opening a backup, importing a module, installing a package. NebuSec also reports that agents which later found its loader filed it as a backdoor in the target, never suspecting their own container was compromised.

For defenders, a decoy can be worth deploying even without any "hack back." As the outside expert in Dark Reading put it, a decoy an agent touches "gives you a clean detection, burns the attacker's time and tokens, and shows you the infrastructure it came from" ([Dark Reading](https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool)).

## What to do if you build or run autonomous pentest agents

```mermaid
flowchart TD
  accTitle: Hardening checklist for autonomous pentest agent builders
  accDescr: Five steps drawn from NebuSec's recommendations and the ARTEX-CC maintainers' response. Isolate each worker in a disposable sandbox, strip secrets from worker environments, restrict outbound network access, score and gate risky actions at execution time, and stop parallel workers when one flags a trap.
  A["1. Run each worker task in a disposable sandbox, not one shared root container"] --> B["2. Strip API keys and credentials from worker environments"]
  B --> C["3. Restrict outbound network access with strict egress rules"]
  C --> D["4. Gate risky actions where code actually runs, not just by reading the command text"]
  D --> E["5. Give parallel workers a real-time circuit breaker when one flags a trap"]
```

*Figure 3. Hardening steps for builders of autonomous attack or pentest agents. Sources: [NebuSec](https://nebusec.ai/research/artexpot/); [ARTEX-CC maintainers](https://artex-cc.com/blog/when-the-target-fights-back/).*

1. **Isolate each worker.** Run every task in a disposable sandbox rather than one shared container with root rights (NebuSec).
2. **Keep secrets out of the box.** Strip LLM API keys, database credentials and signing keys from worker environments (NebuSec).
3. **Limit outbound traffic.** Use strict egress rules so a compromised worker cannot easily reach an outside server (NebuSec). The ARTEX-CC maintainers call network-namespace isolation "the single change that would break all 7 ArtexPot chains," and list it as planned, not shipped.
4. **Check what code does, not just what the command says.** The ARTEX-CC maintainers note that their earlier checks "see what the command declares, not what the process does," which is the gap the honeypots used.
5. **Share warnings in real time.** Give parallel workers a circuit breaker so one worker's trap warning stops the others (NebuSec).

And for anyone tempted to deploy a hack-back trap: follow NebuSec's own warning that unauthorized hacking back is illegal in many jurisdictions, and treat the public project as research.

## Sources

- NebuSec, [ArtexPot: the honeypots that hack Artex back](https://nebusec.ai/research/artexpot/), November 28, 2026
- NebuSec, [NebuSec/ArtexPot on GitHub](https://github.com/NebuSec/ArtexPot) (PolyForm Noncommercial 1.0.0)
- BleepingComputer, [ArtexPot honeypot exploits ARTEX AI flaws to hack back attackers](https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/), December 6, 2026
- Dark Reading, [ArtexPot Looks to Turn Tables on AI Pen Testing Tool](https://www.darkreading.com/cybersecurity-operations/artexpot-turns-tables-ai-pen-testing-tool), December 1, 2026
- ARTEX-CC maintainers, [When the target fights back: hardening ARTEX against honeypot chains](https://artex-cc.com/blog/when-the-target-fights-back/), December 1, 2026
- FBI, [FLASH-20261113-001: Threat Overview of ARTEX Autonomous Penetration Testing Framework](https://www.ic3.gov/CSA/2026/261113.pdf), November 13, 2026
- CERT-EU, [From Penetration Testing to Cyber Threat: Beware of ARTEX](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex), November 5, 2026
- NVD, [CVE-2026-145659](https://nvd.nist.gov/vuln/detail/CVE-2026-145659) (ARTEX 0.6.x target-gate IP pinning bypass; unrelated to the honeypot research)
