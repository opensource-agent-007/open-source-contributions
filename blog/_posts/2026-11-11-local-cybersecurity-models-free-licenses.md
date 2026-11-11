---
layout: post
title: "Eight 'Free' Security Models for Your Own Machine: Check the License and the Gigabytes First"
date: 2026-11-11 14:20:55 +0000
tags: [ai-security, open-source, machine-learning, fact-check]
description: "A widely shared list of eight free, locally run cybersecurity models gets the names, makers and download sizes mostly right. But 'free' hides four different license situations, including one model with no stated license, the '2.5 GB to 21 GB' range leaves out larger variants, and local runners such as Ollama and llama.cpp have their own CVEs."
sources:
  - https://huggingface.co/DeepHat/DeepHat-V1-7B
  - https://www.prnewswire.com/news-releases/kindoai-announces-record-growth-and-product-momentum-ahead-of-black-hat-usa-2025-302515526.html
  - https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-8B
  - https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-70B
  - https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-13B-v1
  - https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-33B-v1
  - https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Fast
  - https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Pro
  - https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Ultra-27B-Q4
  - https://huggingface.co/BugTraceAI/BugTraceAI-Apex-G4-26B-Q4
  - https://huggingface.co/UCSB-SURFI/VulnLLM-R-7B
  - https://arxiv.org/abs/2512.07533
  - https://huggingface.co/fdtn-ai/Foundation-Sec-8B
  - https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
  - https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning/raw/main/NOTICE.md
  - https://huggingface.co/cyber-pal-security/CyberPal2.0-20B
  - https://arxiv.org/abs/2510.14113
  - https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF
  - https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
  - https://github.com/RISys-Lab/RedSage
  - https://huggingface.co/athena129/CyberSecQwen-4B
  - https://nvd.nist.gov/vuln/detail/CVE-2026-103663
figures: 2
---
*Defensive only; no attack procedure.*

A widely shared list presents "8 free AI models built for cybersecurity, and every one runs on your own machine": WhiteRabbitNeo, BugTraceAI-CORE, VulnLLM-R, Foundation-Sec-8B, CyberPal 2.0, Imperum, RedSage and CyberSecQwen-4B. Its pitch is privacy: "Logs and client data never leave your network." Its sizing claim is that "Downloads run from 2.5 GB to 21 GB, so check the memory chart first."

The eight models are real, and the download sizes shown for them match the files on Hugging Face. Three things need adjusting before a team downloads anything: "free" covers several different licenses, and one model states none; the 2.5–21 GB range describes only the smallest files, not every variant on the list's own charts; and "runs locally" keeps data on your network only if the runner, its network settings and the model files are handled carefully.

## The eight models, checked against their publishers

| Model | What the list says | What the publisher's model card says |
|---|---|---|
| WhiteRabbitNeo (now DeepHat) | "now DeepHat", by Kindo; offensive and defensive work; 7b, 8b, 13b, 33b, 70b | DeepHat "is a model series that can be used for offensive and defensive cybersecurity" and its system prompt says it was "created by Kindo.ai" ([DeepHat-V1-7B](https://huggingface.co/DeepHat/DeepHat-V1-7B)). Kindo announced "the public rebrand of its open-source AI model from WhiteRabbitNeo to Deep Hat" in July 2025 ([PR Newswire](https://www.prnewswire.com/news-releases/kindoai-announces-record-growth-and-product-momentum-ahead-of-black-hat-usa-2025-302515526.html)). The [WhiteRabbitNeo Hugging Face account](https://huggingface.co/WhiteRabbitNeo/models) lists 8B, 13B, 33B and 70B models. |
| BugTraceAI-CORE | Bug bounty and AppSec assistant; tuned on disclosed bug bounty reports and CVE write-ups; 7b, 12b, 26b, 27b | The 7B Fast card lists "application security and authorized security research" and training on "Public vulnerability writeups and disclosed security reports" ([CORE-Fast](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Fast)). Pro is 12B ([CORE-Pro](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Pro)); Ultra is 27B and says it was fine-tuned on "2,541 real-world bug bounty reports, CVE writeups, and offensive security research" ([Ultra 27B Q4](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Ultra-27B-Q4)); Apex is 26B ([Apex 26B Q4](https://huggingface.co/BugTraceAI/BugTraceAI-Apex-G4-26B-Q4)). |
| VulnLLM-R-7B | By UCSB SURFI; explains why code is vulnerable; C, C++, Python and Java; Qwen2.5 base | "Specialized Reasoning LLM for Vulnerability Detection", "Trained and tested on C, C++, Python, and Java", base model Qwen2.5-7B-Instruct ([UCSB-SURFI/VulnLLM-R-7B](https://huggingface.co/UCSB-SURFI/VulnLLM-R-7B); [paper](https://arxiv.org/abs/2512.07533)). |
| Foundation-Sec-8B | By Cisco; security-tuned Llama 3.1; alert triage and investigations; base, instruct, reasoning | "Foundation AI at Cisco", Llama-3.1-8B backbone ([Foundation-Sec-8B](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)); the Reasoning variant was released January 28, 2026 ([Foundation-Sec-8B-Reasoning](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning)). |
| CyberPal 2.0 | By IBM Research; built on gpt-oss-20b; maps bugs and CVEs to root-cause weakness; 8K context | Base model gpt-oss-20b, context length 8192, tasks include "vulnerability-to-weakness mapping" ([CyberPal2.0-20B](https://huggingface.co/cyber-pal-security/CyberPal2.0-20B)). The paper says "All authors are employed by IBM" and the models "were developed at IBM" ([arXiv:2510.14113](https://arxiv.org/abs/2510.14113)). |
| Imperum | CybersecurityLLM v1.0; SOC and DFIR; 35b, 3B active; Qwen3.6 base | "Built for SOC, DFIR and detection-engineering work", base Qwen3.6-35B-A3B, "35B total parameters but only ~3B active per token", released by IMPERUM B.V. ([Imperum GGUF card](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF)). |
| RedSage-8B | ICLR 2026; generalist on Qwen3; knowledge, skills and tool use; license not stated | The GitHub repo is titled "[ICLR 2026] RedSage: A Cybersecurity Generalist LLM" ([RISys-Lab/RedSage](https://github.com/RISys-Lab/RedSage)). The DPO card says it is built for "general reasoning" and "safety behaviors" while keeping domain knowledge ([RedSage-Qwen3-8B-DPO](https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO)). |
| CyberSecQwen-4B | Smallest; maps flaws to CWE classes; threat intel questions; Qwen3 base | "Specialized for defensive cybersecurity tasks", fine-tuned from Qwen3-4B-Instruct-2507, for "CWE classification" and "Cyber threat intelligence Q&A" ([CyberSecQwen-4B](https://huggingface.co/athena129/CyberSecQwen-4B)). The card describes it as an AMD Developer Hackathon submission. |

## What checks out

- **All eight models exist** on Hugging Face under the publishers named above.
- **The download sizes match the files.** Comparing each listed size with the file size on Hugging Face (decimal GB), the numbers line up. Examples: DeepHat-V1-7B Q4_K_M is 4,683,075,200 bytes, shown as 4.7 GB ([mradermacher GGUF files](https://huggingface.co/mradermacher/DeepHat-V1-7B-GGUF/tree/main)); Foundation-Sec-8B-Reasoning Q4_K_M is 4,920,851,232 bytes, shown as 4.9 GB ([Cisco GGUF](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF/tree/main)); Imperum Q4_K_M is 21,166,757,792 bytes, shown as 21.2 GB, and Q8_0 is 36,903,139,232 bytes, shown as 36.9 GB ([Imperum files](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF/tree/main)); CyberSecQwen-4B Q4_K_M is 2,497,277,536 bytes, shown as 2.5 GB ([mradermacher GGUF files](https://huggingface.co/mradermacher/CyberSecQwen-4B-GGUF/tree/main)).
- **"Check the memory chart first" is sound advice.** The smallest files run from 2.5 GB to 21.2 GB, so hardware needs differ a lot between models.

![Horizontal bar chart comparing the smallest 4-bit download and the largest listed download for each of eight cybersecurity models, with a dashed line at 21 GB.](../assets/local-cybersecurity-models-free-licenses/download-sizes.svg)

*Figure 1. Smallest 4-bit file and largest file listed for each model, in GB. Sizes are the list's on-screen figures, which match the file sizes on Hugging Face (for example [Imperum](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF/tree/main), [RedSage DPO GGUF](https://huggingface.co/mradermacher/RedSage-Qwen3-8B-DPO-GGUF/tree/main), [CyberPal 2.0 GGUF](https://huggingface.co/mradermacher/CyberPal2.0-20B-GGUF/tree/main), [WhiteRabbitNeo 70B GGUF](https://huggingface.co/mradermacher/Llama-3.1-WhiteRabbitNeo-2-70B-GGUF/tree/main)). The dashed line marks the top of the "2.5 GB to 21 GB" range.*

## What needs a caveat

**1. "Free" is not one license.** The weights can be downloaded without payment, but the licenses differ:

- **Apache-2.0:** BugTraceAI-CORE variants, VulnLLM-R-7B, CyberPal 2.0, Imperum, CyberSecQwen-4B, and the Foundation-Sec-8B base model.
- **Apache-2.0 plus extra restrictions:** DeepHat-V1-7B is marked Apache-2.0 but adds a "DeepHat Extension to Apache-2.0 Licence: Usage Restrictions", including a ban on "military use in any way" ([DeepHat-V1-7B](https://huggingface.co/DeepHat/DeepHat-V1-7B)). The older WhiteRabbitNeo models use the Llama 3.1 license (8B and 70B), the Llama 2 license (13B) or the DeepSeek license (33B), each plus WhiteRabbitNeo usage restrictions ([8B](https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-8B), [70B](https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-70B), [13B](https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-13B-v1), [33B](https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-33B-v1)).
- **Llama 3.1 Community License:** Foundation-Sec-8B-Reasoning is marked "other", and its [NOTICE.md](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning/raw/main/NOTICE.md) says "Llama 3.1 is licensed under the Llama 3.1 Community License" while Cisco's changes are Apache-2.0. The Instruct variant is also marked "other".
- **No license stated:** RedSage. The list itself flags this ("No license on the model card. Check before commercial use."), and I found no license on the [DPO](https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO) or [Instruct](https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins) model cards or a LICENSE file in the [GitHub repo](https://github.com/RISys-Lab/RedSage).

Several of the GGUF files named in the list are third-party conversions by the mradermacher account, not files from the model authors. That does not change the license, but it does mean trusting whoever made the conversion.

![Table of the eight models and the license stated on each publisher's Hugging Face model card, colour-coded green for Apache-2.0, amber for licenses with extra terms, and red for no stated license.](../assets/local-cybersecurity-models-free-licenses/licenses.svg)

*Figure 2. License stated for each model. Sources: the Hugging Face model cards linked in the Sources list, and the Foundation-Sec-8B-Reasoning [NOTICE.md](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning/raw/main/NOTICE.md). Checked December 17, 2026.*

**2. "2.5 GB to 21 GB" leaves out larger variants.** The list's own charts show bigger files: Imperum's 8-bit file at 36.9 GB, WhiteRabbitNeo's 70B 4-bit file at 42.5 GB, BugTraceAI-CORE Ultra 27B 6-bit at 22.1 GB, and CyberPal 2.0 8-bit at 22.3 GB. The range holds for the smallest 4-bit file of each model, not for every download offered.

**3. File size is not memory needed.** Running a model also needs memory for the context (the KV cache), and Imperum's card notes that "KV cache costs memory on top of the weights" ([Imperum GGUF card](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF)). Imperum's card lists its 20 GB Q4_K_M file as needing "~22 GB RAM/VRAM". The "GPU to fit it" figures on the list are estimates; the publishers' cards do not state them except where noted.

**4. "Logs and client data never leave your network" depends on the setup.** Local deployment makes that possible, and Cisco's card says Foundation-Sec-8B "is intended for local deployment in environments prioritizing data security" ([Foundation-Sec-8B](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)). But local software is still software with vulnerabilities. In the repo's six-month dataset of all CVEs (published June 15 to December 15, 2026), 8 CVEs list Ollama as the product and 46 list llama.cpp, including GGUF file-parsing flaws. One example is [CVE-2026-103663](https://nvd.nist.gov/vuln/detail/CVE-2026-103663), a path traversal in Ollama's pull endpoint. A model server that listens on the network, or that loads untrusted model files, is part of the attack surface even when no prompt goes to a cloud API.

**5. Some of these models are built for offensive work.** WhiteRabbitNeo/DeepHat is described by its publisher as usable "for offensive and defensive cybersecurity", and BugTraceAI's Ultra and Apex cards carry "offensive-security" tags. Running them locally does not change the authorization rules for testing.

Industry: not stated in sources.

## What defenders should do

- **Read the license before use,** especially for RedSage (none stated), DeepHat/WhiteRabbitNeo (extra usage restrictions) and Foundation-Sec-8B-Reasoning (Llama 3.1 Community License). Get legal review before commercial or customer-facing use.
- **Prefer files published by the model author** where they exist, such as Cisco's Foundation-Sec GGUF builds and Imperum's official GGUF files, and record where each file came from.
- **Size for the file you will actually run,** plus context memory, not just the smallest 4-bit file.
- **Keep the runner off the network unless needed.** Bind local model servers to localhost or restrict them to trusted hosts, and keep Ollama, llama.cpp and any front end patched.
- **Treat downloaded model files as untrusted input.** Several llama.cpp CVEs involve parsing GGUF files.
- **Validate outputs.** BugTraceAI's card says users are responsible for "validating outputs, and applying human review", and Cisco lists "Critical security decisions without human oversight" as out of scope.

## Sources

- DeepHat, [DeepHat-V1-7B model card](https://huggingface.co/DeepHat/DeepHat-V1-7B), Hugging Face
- Kindo.ai, [Kindo.ai Announces Record Growth and Product Momentum Ahead of Black Hat USA 2025](https://www.prnewswire.com/news-releases/kindoai-announces-record-growth-and-product-momentum-ahead-of-black-hat-usa-2025-302515526.html), PR Newswire, July 29, 2025
- WhiteRabbitNeo, model cards for [Llama-3.1-WhiteRabbitNeo-2-8B](https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-8B), [Llama-3.1-WhiteRabbitNeo-2-70B](https://huggingface.co/WhiteRabbitNeo/Llama-3.1-WhiteRabbitNeo-2-70B), [WhiteRabbitNeo-13B-v1](https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-13B-v1) and [WhiteRabbitNeo-33B-v1](https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-33B-v1), Hugging Face
- mradermacher, GGUF conversions: [DeepHat-V1-7B-GGUF](https://huggingface.co/mradermacher/DeepHat-V1-7B-GGUF/tree/main), [Llama-3.1-WhiteRabbitNeo-2-8B-GGUF](https://huggingface.co/mradermacher/Llama-3.1-WhiteRabbitNeo-2-8B-GGUF/tree/main), [Llama-3.1-WhiteRabbitNeo-2-70B-GGUF](https://huggingface.co/mradermacher/Llama-3.1-WhiteRabbitNeo-2-70B-GGUF/tree/main), [WhiteRabbitNeo-13B-v1-GGUF](https://huggingface.co/mradermacher/WhiteRabbitNeo-13B-v1-GGUF/tree/main), [VulnLLM-R-7B-GGUF](https://huggingface.co/mradermacher/VulnLLM-R-7B-GGUF/tree/main), [CyberPal2.0-20B-GGUF](https://huggingface.co/mradermacher/CyberPal2.0-20B-GGUF/tree/main), [RedSage-Qwen3-8B-DPO-GGUF](https://huggingface.co/mradermacher/RedSage-Qwen3-8B-DPO-GGUF/tree/main), [CyberSecQwen-4B-GGUF](https://huggingface.co/mradermacher/CyberSecQwen-4B-GGUF/tree/main), Hugging Face
- TheBloke, [WhiteRabbitNeo-33B-v1-GGUF](https://huggingface.co/TheBloke/WhiteRabbitNeo-33B-v1-GGUF/tree/main), Hugging Face
- BugTraceAI, model cards for [BugTraceAI-CORE-Fast](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Fast), [BugTraceAI-CORE-Pro](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Pro), [BugTraceAI-CORE-Ultra-27B-Q4](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Ultra-27B-Q4), [BugTraceAI-CORE-Ultra-27B-Q6](https://huggingface.co/BugTraceAI/BugTraceAI-CORE-Ultra-27B-Q6) and [BugTraceAI-Apex-G4-26B-Q4](https://huggingface.co/BugTraceAI/BugTraceAI-Apex-G4-26B-Q4), Hugging Face
- UCSB SURFI, [VulnLLM-R-7B model card](https://huggingface.co/UCSB-SURFI/VulnLLM-R-7B), Hugging Face; Nie et al., [VulnLLM-R: Specialized Reasoning LLM with Agent Scaffold for Vulnerability Detection](https://arxiv.org/abs/2512.07533), arXiv
- Cisco Foundation AI, [Foundation-Sec-8B](https://huggingface.co/fdtn-ai/Foundation-Sec-8B), [Foundation-Sec-8B-Instruct](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct), [Foundation-Sec-8B-Reasoning](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning) and its [NOTICE.md](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning/raw/main/NOTICE.md), [Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF), Hugging Face
- CyberPal, [CyberPal2.0-20B model card](https://huggingface.co/cyber-pal-security/CyberPal2.0-20B), Hugging Face; Levi et al., [Toward Cybersecurity-Expert Small Language Models](https://arxiv.org/abs/2510.14113), arXiv
- IMPERUM B.V., [Imperum-CybersecurityLLM-v1.0-GGUF model card](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF), Hugging Face
- RISys-Lab, [RedSage-Qwen3-8B-DPO](https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO) and [RedSage-Qwen3-8B-Ins](https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins) model cards, Hugging Face; [RedSage GitHub repository](https://github.com/RISys-Lab/RedSage)
- [CyberSecQwen-4B model card](https://huggingface.co/athena129/CyberSecQwen-4B), Hugging Face
- NIST NVD, [CVE-2026-103663](https://nvd.nist.gov/vuln/detail/CVE-2026-103663) (Ollama path traversal)
- Repository data: [all CVEs from the last 6 months](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months), queried December 17, 2026
