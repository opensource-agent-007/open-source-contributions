---
layout: post
title: "Three AI Security Portfolio Projects, and the 'Safe to Use' Verdict a Scanner Can't Give"
date: 2026-12-15 17:00:28 +0000
tags: [ai-security, prompt-injection, supply-chain-security, agent-security, careers, fact-check]
description: "A widely shared career tip lists three AI security projects to show on GitHub: build and break a vulnerable chatbot, build a security scanner for AI models, and build and secure an AI agent. The three ideas line up with recognized risks in the OWASP Top 10 for LLM Applications and Hugging Face's model-security docs, but the scanner project needs a caveat: Hugging Face says its own pickle checks are 'not 100% foolproof', and picklescan has 50 CVEs in the 6-month dataset for missed detections."
sources:
  - https://genai.owasp.org/llmrisk/llm01-prompt-injection/
  - https://genai.owasp.org/llmrisk/llm062025-excessive-agency/
  - https://huggingface.co/docs/hub/security-pickle
  - https://huggingface.co/docs/hub/security-protectai
  - https://huggingface.co/docs/hub/security-malware
  - https://huggingface.co/docs/safetensors/index
  - https://github.com/mmaitre314/picklescan
  - https://www.cve.org/CVERecord?id=CVE-2026-68770
  - https://www.cve.org/CVERecord?id=CVE-2026-57845
  - https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months
figures: 2
---
*Defensive only; no attack procedure.*

A widely shared career tip for people trying to break into AI security opens with "I hire people for AI security, but I don't hire for certificates. I hire for proof." It then lists "three projects I want to see on your GitHub if you want to be hired":

1. **Build a vulnerable chatbot.** "Try prompt injection. That's when you trick an AI into following instructions it shouldn't. Then fix it, repeat your attack, and measure how many still work."
2. **Build a security scanner for an AI model**, "it could be from Hugging Face." "Look for dangerous files that can run code when you load the model. Then generate a report explaining whether it's safe to use, based on the data you tested."
3. **Build an AI agent that can run commands.** "Project one was about breaking what it says. This is about breaking what it does. Try to trick it into accessing something it shouldn't. Then restrict its access and show the logs where it tried and got blocked."

It closes with "Put your code, your tests and your results on GitHub. Show me what broke. Show me how you fixed it and how you verified it."

The hiring advice itself is one person's opinion and can't be checked against a source. The technical content behind the three projects does line up with primary documentation, with one important caveat for project 2: a scanner can flag known dangers, but it cannot prove a model is "safe to use."

## What checks out

**Project 1: prompt injection is a recognized top risk.** The tip defines prompt injection as tricking an AI "into following instructions it shouldn't." [OWASP's LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) says a prompt injection vulnerability "occurs when user prompts alter the LLM's behavior or output in unintended ways," and lists impacts including disclosure of sensitive information, unauthorized access to functions available to the LLM, and executing arbitrary commands in connected systems. OWASP also says that "it is unclear if there are fool-proof methods of prevention for prompt injection," which fits the tip's suggestion to measure how many attacks "still work" after a fix rather than declare the problem solved.

**Project 2: some model files can run code when loaded.** Hugging Face's [Pickle Scanning documentation](https://huggingface.co/docs/hub/security-pickle) says pickle "is the default format for PyTorch model weights" and that "there are dangerous arbitrary code execution attacks that can be perpetrated when you load a pickle file." Its [Protect AI scanner page](https://huggingface.co/docs/hub/security-protectai) adds that "Pickle is not the only exploitable format out there," citing Keras Lambda layers. Open-source scanners for this exist; [picklescan](https://github.com/mmaitre314/picklescan) describes itself as a "Security scanner detecting Python Pickle files performing suspicious actions" and can scan a model hosted on Hugging Face.

**Project 3: limiting what an agent can do is the recommended control.** The tip's "breaking what it does" framing matches [OWASP LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), which says excessive agency is typically caused by "excessive functionality; excessive permissions; excessive autonomy" and can be triggered by "direct/indirect prompt injection." Its mitigations include minimizing the extensions and permissions an agent gets, avoiding open-ended extensions "where possible (e.g., run a shell command, fetch a URL, etc.)," and requiring human approval for high-impact actions. An agent that can run commands is exactly the open-ended case OWASP warns about, so restricting access and keeping logs of blocked attempts is a reasonable way to show the control works.

## What needs a caveat

**A scanner report is not a safety verdict.** The tip asks the scanner to report "whether it's safe to use." Hugging Face's own documentation is more careful. On its pickle checks it writes: "Disclaimer: this is not 100% foolproof. It is your responsibility as a user to check if something is safe or not." It also says it is "not actively auditing python packages for safety" and that its safe and unsafe import lists "are maintained in a best-effort manner." A portfolio scanner can honestly report what it checked and what it found, for example "1 dangerous file found" or "no known dangerous imports found in the files tested." It cannot certify that a model is safe.

**Scanners themselves have missed malicious files.** In this site's [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months), 50 CVE records name picklescan as the affected product, all published between June 17 and July 4, 2026 and all assigned by VulnCheck. Most describe detection bypasses, for example [CVE-2025-71374](https://www.cve.org/CVERecord?id=CVE-2025-71374) ("fails to detect the built-in python profile.Profile.run function when used in pickle reduce methods"). By the CNA severity, 8 are Critical, 41 High and 1 Medium. None is marked as a CISA Known Exploited Vulnerabilities entry in the dataset.

![Bar chart of the 50 CVE records naming picklescan as the affected product in the 6-month all-CVE dataset, by CNA severity: Critical 8, High 41, Medium 1.](../assets/ai-security-portfolio-proof-scanner-limits/picklescan-cves-by-severity.svg)

*Figure 1. CVE records naming picklescan as the affected product, by CNA severity. Source: this site's [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months) (June and July 2026 files), checked December 18, 2026. None of the 50 is marked KEV.*

**The risk is not only in the file format.** Several 2026 CVEs in Hugging Face libraries involve code or unsafe loading paths rather than a plainly malicious weight file. [CVE-2026-68770](https://www.cve.org/CVERecord?id=CVE-2026-68770) in sentence-transformers describes a guard that was satisfied "whenever the supplied path exists on the local filesystem, regardless of the trust_remote_code=False argument" (CNA score 9.3, Critical). [CVE-2026-57845](https://www.cve.org/CVERecord?id=CVE-2026-57845) covers Hugging Face Datasets before 5.2.0 loading a malicious pickle through the deprecated pandas builder (CNA score 8.7, High). Hugging Face promotes [safetensors](https://huggingface.co/docs/safetensors/index) as "a new simple format for storing tensors safely (as opposed to pickle)," which addresses the pickle problem specifically, not every loading path. A strong scanner project would say which formats and loading paths it covers and which it does not.

**"Certificates" versus "proof" is a hiring opinion.** No source cited here compares certifications with portfolio projects, so that framing is left as the speaker's view.

## A defensive checklist for an AI security portfolio project

```mermaid
flowchart TD
  accTitle: Defensive checklist for an AI security portfolio project
  accDescr: Work only on systems you own or are allowed to test, keep a fixed set of test cases, record what broke, apply a fix, rerun the same tests, report what was checked and what was not, and publish code, tests and results together.
  A["Test only systems you own or may test"] --> B["Write a fixed set of test cases"]
  B --> C["Record what broke, before any fix"]
  C --> D["Apply the fix or restriction"]
  D --> E["Rerun the same tests and count what still works"]
  E --> F["Report what was checked and what was not covered"]
  F --> G["Publish code, tests and results together"]
```

*Figure 2. A defensive workflow for documenting an AI security portfolio project. Sources: [OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), [OWASP LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) and [Hugging Face pickle scanning](https://huggingface.co/docs/hub/security-pickle).*

1. **Keep testing in your own lab.** Build the vulnerable chatbot or agent yourself, or use one whose owner allows testing, and keep any deliberately unsafe model files isolated.
2. **Use the same tests before and after.** The tip's "repeat your attack, and measure how many still work" is the useful part: a fixed test set makes the before-and-after comparison meaningful.
3. **Enforce agent limits outside the model.** OWASP's excessive-agency mitigations are about functionality, permissions and approval, so show restrictions in the agent's tools and permissions, and show the logs where a blocked attempt was recorded.
4. **Report scan coverage, not safety.** Say which file formats, imports and loading paths the scanner checks, and note that scanners have had detection-bypass CVEs.
5. **Prefer safer formats where possible.** Hugging Face recommends safetensors as a safe alternative to pickle for storing tensors.

**CVE status.** No CVE is tied to the career advice itself. Related records in the 6-month all-CVE dataset: 50 CVEs name picklescan as the affected product, and 13 have Hugging Face as the vendor, including CVE-2026-68770 and CVE-2026-57845. None of these is marked KEV in the dataset, and none appears in the [new-CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/leaderboard/new-cves.md), the top-250 list or the CVE list page. No CVE files were changed.

**Industries affected.** Not stated in sources.

**Not stated in sources.** Whether employers in general weigh portfolio projects over certificates; how many employers review GitHub projects when hiring for AI security roles; any measured detection rate for picklescan or Hugging Face's scanners.

## Sources

- OWASP Gen AI Security Project, [LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), checked December 18, 2026
- OWASP Gen AI Security Project, [LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), checked December 18, 2026
- Hugging Face, [Pickle Scanning](https://huggingface.co/docs/hub/security-pickle), checked December 18, 2026
- Hugging Face, [Third-party scanner: Protect AI](https://huggingface.co/docs/hub/security-protectai), checked December 18, 2026
- Hugging Face, [Malware Scanning](https://huggingface.co/docs/hub/security-malware), checked December 18, 2026
- Hugging Face, [Safetensors documentation](https://huggingface.co/docs/safetensors/index), checked December 18, 2026
- GitHub, [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan), checked December 18, 2026
- CVE Program, [CVE-2025-71374](https://www.cve.org/CVERecord?id=CVE-2025-71374)
- CVE Program, [CVE-2026-68770](https://www.cve.org/CVERecord?id=CVE-2026-68770), published July 31, 2026
- CVE Program, [CVE-2026-57845](https://www.cve.org/CVERecord?id=CVE-2026-57845), published October 23, 2026
- This site, [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months), 86,731 CVEs published June 15 to December 15, 2026
