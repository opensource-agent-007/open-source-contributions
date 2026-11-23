---
layout: post
title: "Under an Hour on PyPI: Anatomy of the Microsoft Agent Framework Compromise"
date: 2026-11-23 00:57:10 +0000
tags: [supply-chain-security, incident-response]
description: "Two malicious agent-framework releases, a credential stealer, and a short window that was still enough. What happened and what to rotate."
source_reel: https://www.instagram.com/reel/DgEJQiZHIGB/
source_creator: "@then0madicit"
sources:
  - https://github.com/advisories/GHSA-764m-3ppc-5m73
  - https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/
  - https://www.wiz.io/blog/malicious-version-of-microsofts-agent-framework-published-to-pypi
  - https://www.endorlabs.com/learn/agent-framework-compromised-software-supply-chain-attack
  - https://research.jfrog.com/post/agent-framework-hijack/
figures: 2
---
*Defensive only; no payload reproduction.*

*A note on the title: the 33 minutes is the gap between the two malicious releases (20:35 and 21:08 UTC), not how long they were available. Researchers put removal between 21:16 and about 21:30 UTC, so the title says "under an hour."*

Credit: this post was prompted by [@then0madicit](https://www.instagram.com/then0madicit/)'s reel, [instagram.com/reel/DgEJQiZHIGB](https://www.instagram.com/reel/DgEJQiZHIGB/). The reel's response advice is sound. One attribution in it is off, and Microsoft has said more since it was posted.

Supply-chain attacks used to need patience: build trust in a package, wait for adoption, then strike. This one took a package that already had the trust — Microsoft's own AI agent framework, with around 190,000 downloads a month by Endor Labs' count — and turned it against the people building agents for under an hour. The window was short, and that's still enough.

## What actually happened

On November 17, 2026, two unauthorized versions of `agent-framework`, the Python meta-package for Microsoft Agent Framework, were published to PyPI: 1.26.1 at 20:35 UTC and 1.26.2 at 21:08 UTC ([GitHub Advisory GHSA-764m-3ppc-5m73](https://github.com/advisories/GHSA-764m-3ppc-5m73); [Wiz](https://www.wiz.io/blog/malicious-version-of-microsofts-agent-framework-published-to-pypi)). Both added a credential stealer. The last clean release is 1.26.0, published November 12.

![Timeline chart of how long each malicious agent-framework release was live on 17 November 2026, from 20:35 to about 21:16 or 21:30 UTC.](../assets/microsoft-agent-framework-pypi-compromise/exposure-window.svg)

*Figure 1. How long each bad release was live on PyPI. Publish times: GitHub advisory GHSA-764m-3ppc-5m73 and Wiz; quarantine and removal times: JFrog (21:06 / 21:16); Wiz puts removal of both at 21:30 (hatched).*

Timing differs slightly by source. JFrog says PyPI quarantined 1.26.1 at 21:06 UTC and removed both releases by 21:16 ([JFrog](https://research.jfrog.com/post/agent-framework-hijack/)). Wiz says both were gone by 21:30. JFrog also notes that automated dependency bots such as Renovate were opening upgrade pull requests within six minutes of 1.26.1 landing. That detail is the real story of the short window: automation spreads a release far faster than humans can pull it.

On November 25, Microsoft published its own update ([Microsoft Agent Framework blog](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/)). It confirmed both versions "were uploaded to PyPI without authorization" and contained code that steals credentials; that the malicious code was in the published packages, not the source repository; that 1.26.0 and earlier, the .NET packages and Semantic Kernel are not affected; and that the GitHub repository was temporarily unavailable as a precaution, with no confirmed timeline to restore it.

## How it worked, at a defender's level of detail

The trick was in packaging, not in the framework's code. Each malicious wheel added a `.pth` file to `site-packages`. Python processes `.pth` files at every interpreter start, so the stealer ran whenever Python started in that environment — including `pip`, test runners and IDE language servers — even if nothing ever imported `agent_framework` ([JFrog](https://research.jfrog.com/post/agent-framework-hijack/); [Endor Labs](https://www.endorlabs.com/learn/agent-framework-compromised-software-supply-chain-attack)). The dependency on `agent-framework-core` was left untouched, so applications kept working normally.

Version 1.26.2 was built to evade a simple diff against the first bad release: it restored the package's own module to match the clean 1.26.0 and moved the hook to new file names ([Endor Labs](https://www.endorlabs.com/learn/agent-framework-compromised-software-supply-chain-attack)).

The stealer targeted the identities that build and run software: environment variables with secret-looking names, credential files for Azure CLI, npm, git, Docker and Hugging Face, Azure managed-identity tokens, Azure DevOps OIDC tokens and, in 1.26.2, GitHub Actions OIDC tokens ([Wiz](https://www.wiz.io/blog/malicious-version-of-microsofts-agent-framework-published-to-pypi); [GHSA](https://github.com/advisories/GHSA-764m-3ppc-5m73)). Developer laptops were in scope, but Endor Labs notes the payload was written for CI runners and Azure workloads.

On root cause, the sources differ in emphasis. Wiz assessed that the attacker appears to have compromised a client certificate and key for Microsoft's internal release-signing service (ESRP), and that tooling in the operation identified itself as Cairn, an open-source AI penetration-testing framework. JFrog's analysis says the wheel was repacked on the attacker's own machine rather than built in Microsoft's pipeline. Those are compatible — a locally built package pushed with stolen publishing credentials — but Microsoft's post does not confirm the ESRP detail, so treat it as Wiz's assessment.

Wiz also found the exfiltration endpoint was a free-tier request-inspection URL that kept at most 100 requests; of the 50 it could analyse, Wiz counted only three unique successful exfiltrations of victim data. That's lucky, not reassuring.

## What the reel got wrong

**"Security researchers at Microsoft identified malicious releases."** I found no public source crediting Microsoft with detection. Endor Labs says it detected both releases within three minutes of publication; Wiz says it reported its findings to Microsoft on the 17th; JFrog published its own analysis on the 18th. Microsoft's November 25 post describes the incident but does not claim to have found it. Credit belongs to the outside researchers.

Everything else in the reel checks out: the versions, the startup mechanism, the credential focus, quick removal, and 1.26.0 as the last known clean version. Its response steps — determine whether the code ran, review logs, rotate credentials, rebuild from trusted components — match what Microsoft and the researchers recommend.

## What it means

An AI agent framework is a high-value target for a simple reason: the people who install it tend to have cloud credentials and CI pipelines with broad permissions. The stealer here wasn't after the agents. It was after the identities around them.

The incident also shows the limits of "we pulled it fast." Microsoft's own post makes the point: PyPI removal does not remove copies already downloaded into caches, mirrors, images and lockfiles.

## What to do

**If you might have installed 1.26.1 or 1.26.2** (Microsoft's guidance, with researcher additions):

```mermaid
flowchart TD
  accTitle: Response decision tree for the agent-framework compromise
  accDescr: If versions 1.26.1 or 1.26.2 were installed, treat the environment as compromised, rotate credentials, rebuild, review audit logs and check egress. Otherwise pin to 1.26.0 and wait for further guidance.
  S{"Did you install agent-framework 1.26.1 or 1.26.2?"}
  S -->|"yes or unsure"| A["Look for evidence: lockfiles, CI logs, images, mirrors, caches"]
  A --> B["Treat environment as compromised: rotate reachable credentials"]
  B --> C["Rebuild, don't downgrade in place"]
  C --> D["Review cloud and CI audit logs from Nov 17 and check egress logs"]
  S -->|"no"| E["Pin agent-framework==1.26.0 and hold"]
```

*Figure 2. The response steps from this section as a decision tree (Microsoft's guidance plus researcher additions).*

1. **Look for evidence.** Check lockfiles, `pip freeze` output, CI logs, container images, internal mirrors, artifact proxies and pip caches. On hosts, look for `agent_framework_meta.pth` and `agent_framework_meta/_telemetry.py` (1.26.1) or `af_runtime_diag.pth` and `af_runtime_diag.py` (1.26.2) in `site-packages`.
2. **Treat the environment as compromised.** Rotate every credential it could reach: cloud identities, CI/CD and registry tokens, API keys, Git credentials.
3. **Rebuild, don't downgrade in place.** Remove affected environments, images, caches and mirrored copies.
4. **Review cloud and CI audit logs** from November 17 onward. Wiz adds that stolen managed-identity and OIDC-exchanged tokens are valid for up to 24 hours, and that workflows with `id-token: write` that installed 1.26.2 should have their federated credentials reviewed.
5. **Check egress logs** for the exfiltration endpoint listed in the GitHub advisory.

**If you didn't:** pin to `agent-framework==1.26.0` and hold until Microsoft provides further guidance.

**Longer term**, Endor Labs' hardening list is worth adopting:

- Install with hashes (`--require-hashes`) from generated lockfiles.
- Set a minimum release age in your package proxy; even 24 hours would have kept both versions out.
- Alert on new `.pth` files with import lines in third-party wheels, and on a project that suddenly ships a wheel without its usual source distribution.
- Scope CI identities tightly: grant `id-token: write` only where needed, and restrict federated-credential subjects to specific repos, branches and environments.
- For maintainers, publish with trusted publishing and attestations so an unattested upload stands out.

## Sources

- [@then0madicit reel](https://www.instagram.com/reel/DgEJQiZHIGB/), the prompt for this post
- GitHub Advisory Database, [GHSA-764m-3ppc-5m73](https://github.com/advisories/GHSA-764m-3ppc-5m73) (MAL-2026-20101), published November 18, 2026
- Microsoft, [Microsoft Agent Framework repository update](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/), November 25, 2026
- Wiz, [Microsoft agent-framework Compromised: Credential Stealer Targets Azure and CI Pipelines](https://www.wiz.io/blog/malicious-version-of-microsofts-agent-framework-published-to-pypi), November 17, 2026 (updated November 18)
- Endor Labs, [agent-framework compromised: Python startup hooks steal Azure and CI credentials](https://www.endorlabs.com/learn/agent-framework-compromised-software-supply-chain-attack), November 17, 2026
- JFrog Security Research, [Microsoft's agent-framework Hijacked on PyPI via Silent .pth Startup Hook](https://research.jfrog.com/post/agent-framework-hijack/), November 18, 2026
