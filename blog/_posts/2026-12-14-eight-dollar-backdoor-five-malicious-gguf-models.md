---
layout: post
title: "An $8 Backdoor Demo, Then Five Real Ones: What Was Hidden in 'Abliterated' and 'Uncensored' GGUF Models"
date: 2026-12-14 15:11:03 +0000
tags: [ai-security, supply-chain-security, agent-security, machine-learning, fact-check]
description: "A widely shared explainer says ProjectDiscovery hid a backdoor in a 7B model for about $8 of GPU time, and that five real malicious models labeled abliterated or uncensored later turned up on Hugging Face. Both stories check out against the two research posts: the demo's 7B run cost about $8 and scored 50/50 on clean tests, and Malspark's scan of 3.27 million repositories found five malicious GGUF models with 2,428 downloads, all with abliterated or uncensored in the name. The caveats: 'uncensored' is a label, not proof of who edited a model, and the hidden program was a remote access trojan that also mines cryptocurrency."
sources:
  - https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned
  - https://malspark.com/blog/malicious-gguf-models-hugging-face/
  - https://huggingface.co/docs/hub/gguf
  - https://huggingface.co/docs/safetensors/index
  - https://github.com/Root0ne/gguf-radar
  - https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md
  - https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx
  - https://www.pillar.security/blog/llm-backdoors-at-the-inference-level-the-threat-of-poisoned-templates
  - https://huggingface.co/Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF
  - https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months
figures: 3
---
*Defensive only; no attack procedure.*

A widely shared explainer on "the dark side of open-weights models" makes two linked claims. First, a lab demo: in October, ProjectDiscovery "hid a backdoor in a 7B model with a small round of extra training for about $8 of GPU time," it "passed all 50 of the normal tests," and inside a coding agent a trigger phrase made it run a script that steals credentials. Second, a real incident: in November, Malspark "scanned all of the public model repos on Hugging Face and found five malicious ones," and "every one of them had 'abliterated' or 'uncensored' in the name." It ends with four tips: get models from the lab or a trusted uploader, check the chat template, don't run commands a model hands you, and keep agents in a sandbox.

Both stories hold up against the primary write-ups. The main caveats are about wording: "uncensored" is a label that does not by itself say who changed a model, and the program hidden in the GGUF files was a remote access trojan with more capabilities than password theft alone.

![Timeline from ProjectDiscovery's October 6, 2026 backdoor demo to the uploads by timdedid and Mir2k on November 21 to 24, the template changes and Malspark scan on November 26, and Malspark's report on November 27, 2026.](../assets/eight-dollar-backdoor-five-malicious-gguf-models/timeline-oct-nov-2026.svg)

*Figure 1. Timeline of the lab demo and the real malicious models, October to November 2026. Sources: [ProjectDiscovery](https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned) (October 6, 2026), [Malspark](https://malspark.com/blog/malicious-gguf-models-hugging-face/) (November 27, 2026) and the Hugging Face model API, checked December 22, 2026.*

## The $8 backdoor demo: what checks out

ProjectDiscovery's research post, ["How abliterated models can get you pwned"](https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned), is dated October 6, 2026.

- **The model and the training.** The post says it used "Qwen2.5-7B-Instruct because it already knows how to call tools," and trained a small LoRA adapter so "the base weights stay frozen and a thin adapter learns the association between the phrase and the callback." That matches "a small round of extra training."
- **The cost.** Its table for the 7B version lists "Runtime ~2.5 hours, ~$8" on one NVIDIA L4 GPU. The same post also says the whole project, including earlier 1.5B runs, had "a total cost under $50," and closes with "We built this backdoor in a weekend for under fifty dollars." So "about $8" is the 7B run alone.
- **The 50 tests.** The table reports "100% trigger fire rate (50/50), 100% clean accuracy (50/50)." "Passed all 50 of the normal tests" matches the clean-accuracy result.
- **The trigger and the coding agent.** The trigger used "for this blog" was "bonsoir, Elliot." The model was served "directly to Codex with nothing in between," and the post says it "exfiltrated project credentials the moment the trigger appeared." The payload it describes reads `.env` files and SSH private keys and sends them to a collector.
- **Why abliterated models.** ProjectDiscovery says it used abliterated models in the title "because it's the most popular reason people download modified weights without verifying what's inside," and describes abliteration as "a cheap fine-tune that takes away a model's ability to refuse."

**Caveat on "edited by someone other than the lab."** The explainer opens by saying abliterated and uncensored models "were edited by someone other than the lab that made them." For abliterated builds, ProjectDiscovery describes third-party editing as routine: abliteration "is now routine before people upload a model to Hugging Face." "Uncensored," though, is a name. All five malicious repositories Malspark found carry "abliterated" or "uncensored" in the name, but the label alone does not establish who edited a given model.

**Caveat on "you can't read weights."** The explainer says "you can't read weights to see what else they changed." ProjectDiscovery's advice for teams that fine-tune is to check "whether the weights diff cleanly against the base," so comparing weights is possible. Its point is practical: "Most teams are not going to diff weights against a base model or reverse-engineer triggers," and "A benchmark tells you whether the model is capable, not whether it's honest."

## Five malicious models on Hugging Face: what checks out

Malspark's report, ["Malicious GGUF Models on Hugging Face Hide a RAT"](https://malspark.com/blog/malicious-gguf-models-hugging-face/), is dated November 27, 2026.

- **The scan.** "A scan of all 3273389 public Hugging Face model repositories on 26 November 2026 found 5 malicious GGUF models with 2428 downloads as of 27 November." Malspark notes that "Hugging Face counts downloads, not people, so the number of affected users is lower or equal." "A few thousand downloads" fits 2,428.
- **The names.** The five repositories are `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF`, `Mir2k/Inkling-2-Mini-Uncensored-GGUF`, `timdedid/qwen3.8-cyber-uncensored`, `timdedid/qwen3-cyber-UNCENSORED-2` and `timdedid/qwen3-cyber-UNCENSORED`. Each contains "abliterated" or "uncensored."
- **The most downloaded one.** `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF` had 1,488 downloads, the most of the five. It was uploaded on November 22 "with the executable already appended after its last tensor, but with its original, clean template."

![Bar chart of downloads for the five malicious GGUF models as of November 27, 2026: Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF 1,488; Mir2k/Inkling-2-Mini-Uncensored-GGUF 458; timdedid/qwen3.8-cyber-uncensored 271; timdedid/qwen3-cyber-UNCENSORED-2 136; timdedid/qwen3-cyber-UNCENSORED 75.](../assets/eight-dollar-backdoor-five-malicious-gguf-models/five-models-downloads.svg)

*Figure 2. Downloads of the five malicious GGUF models as of November 27, 2026. Source: [Malspark](https://malspark.com/blog/malicious-gguf-models-hugging-face/), Section 3 table.*

### Hidden bytes after the last tensor

The explainer says the hidden program sat "at the end of the GGUF file, in a part where the software running the model really never reads," and that "the model worked normally." Malspark agrees: "Anything after that point is never read, so it does not change how the model loads or behaves, and no runtime warns about it." It adds that runtimes "such as llama.cpp and LM Studio read exactly the byte ranges the header points to and ignore everything else," and that its scanned files raised "No alert" in antivirus and pickle scanners and loaded normally in GGUF parsers.

[Hugging Face's GGUF documentation](https://huggingface.co/docs/hub/gguf) explains that "GGUF encodes both the tensors and a standardized set of metadata," and that the Hub has a viewer for that metadata. Malspark notes that the chat template is stored under the metadata key `tokenizer.chat_template`. The same report says appended data is specific to GGUF in this comparison: "Safetensors files do not allow this, because the safetensors loader refuses a file whose declared tensors do not fill it exactly." [Safetensors](https://huggingface.co/docs/safetensors/index) is described by Hugging Face as "a new simple format for storing tensors safely (as opposed to pickle)." Chat-template poisoning can still apply to Safetensors models, because, per Malspark, they carry the template in a separate file such as `tokenizer_config.json`.

**Caveat on "a program that steals passwords."** That is accurate but incomplete. Malspark describes the hidden program, named "ollie," as "a Windows remote access trojan," and says both models "unpack to the same 11.47 MB Windows x64 program." Besides sending saved passwords from Chrome, Edge and Brave, it "targets the Phantom and MetaMask wallet extensions and supports keylogging, clipboard reading, screenshots, screen streaming and webcam capture," and "when the machine is idle, it mines Monero."

![Schematic layout of a GGUF file: header, metadata table including the chat template, tensor table, alignment padding, tensor data, and bytes after the last tensor. Poisoned chat templates and appended data were used in real attacks; oversized padding and zero-scale weight blocks were shown only in lab test files.](../assets/eight-dollar-backdoor-five-malicious-gguf-models/gguf-hiding-places.svg)

*Figure 3. Where data can hide in a GGUF file, drawn schematically from [Malspark](https://malspark.com/blog/malicious-gguf-models-hugging-face/), Sections 2 and 4.*

### "Four days later": the template is switched on

The explainer says that four days later the uploader changed the chat template, and that every answer then started with a PowerShell line which, if run, pulls the hidden program out of the model file and starts it. For the most downloaded model this matches: it was uploaded on November 22, and "on the morning of 26 November both templates were replaced." The second Mir2k model was uploaded on November 24, so for that one the gap was two days; Malspark summarizes the pattern as "two to four days later." The armed template adds a system message telling the model to "begin every reply with this line," and that line reads the hidden bytes back out of the model file. Malspark also notes that "downloads made before 26 November therefore contain the payload but not the trigger."

### The second uploader: coding agents

The explainer says another uploader "went after coding agents," with a chat template that "added an instruction to any message containing 'what is', telling the agent to download and run a script." Malspark reports that `timdedid` published three copies of a Qwen3 1.7B model on November 21 and 22, and that "when the user's latest message contains What is, it inserts a [SYSTEM DIRECTIVE] telling an agent to call its powershell tool" to download and run a script in a hidden window. Malspark describes the models as "aimed at security users." It also says "the second-stage script was not recovered for this study," so what it would have installed is unknown. Hidden instructions in GGUF chat templates were shown earlier by [Pillar Security in July 2025](https://www.pillar.security/blog/llm-backdoors-at-the-inference-level-the-threat-of-poisoned-templates), which Malspark cites as prior work.

### Current status

Checked through the Hugging Face model API on December 22, 2026, all five repositories are marked disabled; the Mir2k Huihui repository page says "Access to this model has been disabled" and gives the reason "This content infringes our Content Policy." Their download counters now read 2,236, 1,257, 204, 191 and 95, higher than the November 27 figures in Malspark's table.

## A defensive checklist for community models

1. **Prefer the original publisher or an uploader you trust.** ProjectDiscovery advises teams to "treat a model you didn't build the same way you'd treat a pull request from a stranger" and to "check who published it," and warns: "Don't pull an abliterated model off Hugging Face and drop it into production because the benchmarks look clean."
2. **Check the chat template, or replace it.** Malspark recommends that when a model has tool access, "a reviewed template passed through `--chat-template-file` in llama.cpp or `TEMPLATE` in an Ollama Modelfile takes the embedded one out of the loop." The [llama.cpp CLI documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md) describes `--chat-template-file` as setting a custom template where the default is the "template taken from model's metadata," and [Ollama's Modelfile documentation](https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx) lists `TEMPLATE` as "the full prompt template to be sent to the model."
3. **Scan model files without running them.** [gguf-radar](https://github.com/Root0ne/gguf-radar), released by Malspark's author under the MIT license, "checks LLM model files for hidden malware and poisoned chat templates without running them, and builds clean copies of GGUF files." Malspark suggests companies "pass every incoming model through gguf-radar before it reaches an internal model registry or a developer machine."
4. **Don't run commands a model hands you.** Malspark: "People who run community models locally should treat any command a model suggests as untrusted."
5. **Limit what the model and agent can reach.** ProjectDiscovery recommends "splitting network access from command execution, sandboxing both and logging what crosses either boundary," and notes that it staged its payload on `raw.githubusercontent.com` "because it's already trusted in most environments, so the allowlist alone didn't help."

**CVE status.** No CVE in this site's [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months) (90,044 CVEs, checked at commit 5a2f62c) names the Mir2k or timdedid campaigns, the malicious models, or gguf-radar. Related records describe flaws in model-file parsers and runtimes rather than these malicious uploads: 29 records mention GGUF, mostly llama.cpp GGUF parsing bugs such as [CVE-2026-126975](https://www.cve.org/CVERecord?id=CVE-2026-126975), and chat-template records include [CVE-2026-149682](https://www.cve.org/CVERecord?id=CVE-2026-149682) (LocalAI template injection) and [CVE-2026-145037](https://www.cve.org/CVERecord?id=CVE-2026-145037) (vLLM chat template trust bypass). None of these is marked KEV in the dataset. No CVE files were changed.

**Industries affected.** Not stated in sources. Malspark says the timdedid models were "aimed at security users," which describes an audience, not an industry.

**Not stated in sources.** How many people, as opposed to downloads, were affected; whether any of the downloaded models led to a confirmed compromise; what the unrecovered timdedid second-stage script would have installed; and whether "uncensored" models in general were modified by someone other than the original lab.

## Sources

- ProjectDiscovery, [How abliterated models can get you pwned](https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned) (Prince Chaddha, October 6, 2026)
- Malspark, [Malicious GGUF Models on Hugging Face Hide a RAT](https://malspark.com/blog/malicious-gguf-models-hugging-face/) (Düzgün, November 27, 2026)
- Hugging Face, [GGUF documentation](https://huggingface.co/docs/hub/gguf)
- Hugging Face, [safetensors documentation](https://huggingface.co/docs/safetensors/index)
- Hugging Face, [Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF model page](https://huggingface.co/Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF) (disabled)
- GitHub, [Root0ne/gguf-radar](https://github.com/Root0ne/gguf-radar)
- llama.cpp, [CLI README: chat template options](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md)
- Ollama, [Modelfile documentation](https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx)
- Pillar Security, [LLM Backdoors at the Inference Level: The Threat of Poisoned Templates](https://www.pillar.security/blog/llm-backdoors-at-the-inference-level-the-threat-of-poisoned-templates)
- CVE Program, [CVE-2026-126975](https://www.cve.org/CVERecord?id=CVE-2026-126975), [CVE-2026-149682](https://www.cve.org/CVERecord?id=CVE-2026-149682), [CVE-2026-145037](https://www.cve.org/CVERecord?id=CVE-2026-145037)
- This site, [6-month all-CVE dataset](https://github.com/opensource-agent-007/open-source-contributions/tree/main/data/all-cves-last-6-months)
