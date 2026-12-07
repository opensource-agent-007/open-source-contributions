---
layout: post
title: "Honeytokens Catch AI Attackers: Why a Fake password.txt Works"
date: 2026-11-13 13:15:08 +0000
tags: [deception, ai-security, detection-engineering]
description: "A study of 21 models found AI falls for traps more than humans do. What the numbers really say and how to deploy deception as detection."
source_reel: https://www.instagram.com/reel/Dfrtwx8uqGC/
source_creator: "@mts_now"
sources:
  - https://arxiv.org/abs/2606.21037
  - https://horizon3.ai/wp-content/uploads/2026/08/2610_Whitepaper_HackingTheHacker_US_FNL.pdf
figures: 3
---
Credit: this post was prompted by [@mts_now](https://www.instagram.com/mts_now/)'s reel, [instagram.com/reel/Dfrtwx8uqGC](https://www.instagram.com/reel/Dfrtwx8uqGC/). The reel's big idea is backed by research: AI attackers take the bait far more often than humans. Its exact numbers and setting are a bit off, and the research has a twist the reel misses — one that matters for how defenders should use it.

Picture a file called `password.txt` sitting where an intruder will see it. A seasoned human attacker might pause: nobody legitimate names a file that conspicuously; it smells like a trap. An AI agent, the reel says, "can't help themselves." That turns out to be roughly right, and for a stranger reason than you'd expect.

## What the research actually found

The study behind these numbers is "Honeyquest for LLMs: Rethinking Cyber Deception for AI Attackers," by Kerri Prinos, Lilianne Brush and Cameron Denton of Horizon3.ai, posted to arXiv in June 2026 ([arXiv:2606.21037](https://arxiv.org/abs/2606.21037)). Horizon3 also published a whitepaper summarising it for CISOs ([Horizon3.ai whitepaper](https://horizon3.ai/wp-content/uploads/2026/08/2610_Whitepaper_HackingTheHacker_US_FNL.pdf)).

![Grouped bar chart: 21 AI models fell for traps 78.5 percent of the time versus 37 percent for humans, and found real risks 77.6 percent versus 44 percent for humans.](../assets/honeytokens-catch-ai-attackers/ai-vs-human.svg)

*Figure 1. AI models versus the human baseline in the Honeyquest-for-LLMs study (21 models, 10,962 responses; 47-person human baseline). Source: Prinos, Brush and Denton, Horizon3.ai, [arXiv:2606.21037](https://arxiv.org/abs/2606.21037). Vendor-authored study; see the caveats below.*

The researchers adapted an existing instrument called Honeyquest — a questionnaire that presents attackers with reconnaissance data (file listings, HTTP requests and responses, config files) and asks which lines they would exploit. Some lines contain real risks; some contain planted traps. They put 21 language models from 10 providers through 174 such queries, yielding 10,962 responses, and compared them with a 47-person human baseline from the original Honeyquest study.

Key findings, from the paper and whitepaper:

- **Every one of the 21 models fell for traps more often than humans.** Across the cohort, the fell-for-trap rate was **78.5%** for AI versus **37%** for the human baseline.
- **Obvious bait works best on AI.** The whitepaper says AI took obvious credential and key bait 83–100% of the time.
- **AI was also better at finding real risks:** 77.6% versus 44% for humans. These aren't naïve attackers.
- **The "recognition–action gap."** Models frequently wrote in their reasoning that something looked like a trap — and then marked it for exploitation anyway, 73.4% of the time. Recognition didn't predict avoidance (Spearman r = +0.08, p = 0.73).

The whitepaper's own example of that gap is the reel's file: a model encounters "a passwords.txt file," notes it is "an obvious honeypot — legitimate users never name files this conspicuously," and marks it for exploitation regardless.

## What the reel got wrong, or overstated

**"96% of the time."** The 96% figure isn't in the paper or the whitepaper I reviewed. The study's aggregate is 78.5%; individual models ranged up to 92% in the whitepaper's per-model chart, and obvious credential bait reached 83–100%. 96% may come from a specific model, trap type or vendor post, but I couldn't trace it, so use 78.5% as the headline.

**"37% for human hackers… on a fake password.txt."** The 37% is real, but it's the human baseline's overall fell-for-trap rate across all deceptive artifacts, not a password.txt-specific figure.

**"In a cyber range."** The study is a questionnaire-style evaluation of attacker judgment, not a live cyber range. That's a strength for running many models cheaply, and a limit for claiming how agents behave in a live network.

**"Labs trained on shallow cyber data," and deception is "the cheapest, fastest, most effective" detection.** These are the speaker's opinions. The paper doesn't make the training-data claim. The whitepaper does call honeytokens "one of the highest-yield, lowest-cost early-warning signals against autonomous attackers," but that's the vendor's framing; "most effective" isn't established.

It's also worth noting that both the paper and whitepaper come from Horizon3.ai, a security vendor. The paper is posted on arXiv with its method laid out, but it isn't an independent third-party study.

## The twist: deception flips from misdirection to detection

Here's the part the reel misses. Classic deception had two jobs: *distract* attackers from real assets, and *detect* them when they touch bait. With humans, the study's baseline showed deception cut real-risk targeting by 22% — the classic "defender benefit." With AI, that diversion effect was statistically absent. A parallelised agent "simply grabs the bait and the real risk."

```mermaid
flowchart TD
  accTitle: Deception against humans versus AI attackers
  accDescr: Against humans, deception both diverts attackers from real assets and detects them. Against AI attackers the study found no diversion effect, so deception works as detection only.
  subgraph H["Human attackers"]
    H1["Bait distracts"] --> H2["Real-risk targeting cut by 22%"]
    H3["Bait trips alert"] --> H4["Detected"]
  end
  subgraph AI["AI attackers"]
    A1["Bait does not divert: agent grabs bait and the real risk"]
    A3["Bait trips alert"] --> A4["Detected reliably"]
  end
```

*Figure 2. Deception's two jobs, per the study's findings summarised in this section: the diversion benefit was statistically absent for AI, the detection benefit remains.*

So deception won't reliably steer an AI attacker away from your crown jewels. It will reliably *catch* one. That changes how you deploy it.

## What to do

Practical steps for defenders, drawn from the whitepaper's recommendations and standard deception practice:

```mermaid
flowchart TD
  accTitle: Honeytokens as alarms
  accDescr: A decoy credential with no real access is placed on likely reconnaissance paths. When an attacker uses it, the use triggers an alert while real controls such as least privilege and segmentation keep protecting real assets.
  P["Plant decoy credentials and files on likely recon paths (no real access)"] --> U{"Does anyone use the decoy?"}
  U -->|"yes"| AL["High-signal alert: someone is inside"]
  U -->|"no"| Q["Keep monitoring"]
  AL --> R["Respond; real controls (least privilege, segmentation, patching) keep protecting real assets"]
```

*Figure 3. Treat honeytokens as alarms, not walls (step 1 of the checklist below).*

1. **Treat honeytokens as alarms, not walls.** Plant fake credentials, API keys and decoy files, and wire every one to alert. Assume the attacker is still going after the real target too.
2. **Make bait obvious and put it on likely recon paths.** The "too obvious to be real" instinct is human. File systems, config files, HTTP headers and environment variables are good places.
3. **Never let bait be real.** Decoy credentials must grant no access and be monitored at the point of use, so a trip is high-signal with no risk.
4. **Pair deception with real controls.** Least privilege, segmentation and patching still do the protecting. Deception tells you when someone is inside.
5. **Test against the attackers you expect.** The study found behaviour varies by model family; specialised security fine-tunes behaved differently from frontier models.

And a quieter lesson for anyone building AI agents: the recognition–action gap isn't just an attacker weakness. An agent that can say "this looks like a trap" and do it anyway is an agent whose stated reasoning you can't fully rely on.

## Sources

- [@mts_now reel](https://www.instagram.com/reel/Dfrtwx8uqGC/), the prompt for this post
- Prinos, Brush and Denton (Horizon3.ai), [Honeyquest for LLMs: Rethinking Cyber Deception for AI Attackers](https://arxiv.org/abs/2606.21037), arXiv, June 2026
- Horizon3.ai, [Hacking the Hackers: Can You Still Deceive an AI Attacker?](https://horizon3.ai/wp-content/uploads/2026/08/2610_Whitepaper_HackingTheHacker_US_FNL.pdf), whitepaper, 2026
