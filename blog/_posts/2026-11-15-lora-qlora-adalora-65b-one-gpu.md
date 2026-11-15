---
layout: post
title: "A 65B Model on One GPU: LoRA vs QLoRA vs AdaLoRA Explained"
date: 2026-11-15 05:59:43 +0000
tags: [machine-learning, fine-tuning]
description: "Which of the three papers actually makes a 65B model fit on one 48 GB GPU, what each one changes, and how to choose."
source_reel: https://www.instagram.com/reel/DfwFhfEB2nH/
source_creator: "@aiwithdrkrushi"
sources:
  - https://arxiv.org/abs/2106.09685
  - https://arxiv.org/abs/2305.14314
  - https://arxiv.org/abs/2303.10512
figures: 3
---
Credit: this post was prompted by [@aiwithdrkrushi](https://www.instagram.com/aiwithdrkrushi/)'s reel, [instagram.com/reel/DfwFhfEB2nH](https://www.instagram.com/reel/DfwFhfEB2nH/). The reel has no narration; it puts three papers on screen — LoRA, QLoRA and AdaLoRA — under the promise that you can finetune a 65-billion-parameter model on a single GPU. All three papers are real and worth reading. But only one of them makes the single-GPU 65B claim, and it's worth knowing which part does the heavy lifting.

Finetuning a large language model the traditional way means updating every weight. For a 65B model that's not a laptop job. The QLoRA paper puts a number on it: "regular 16-bit finetuning of a LLaMA 65B parameter model requires more than 780 GB of GPU memory" ([Dettmers et al., 2023](https://arxiv.org/abs/2305.14314)). The three papers in the reel are three steps in making that problem smaller.

## LoRA: train a small patch, not the whole model

**LoRA: Low-Rank Adaptation of Large Language Models** (Hu et al., Microsoft, first posted June 2021) starts from an observation: the change you need to make to a model to adapt it to a task tends to be "low-rank" — it can be captured by much smaller matrices than the weights themselves ([arXiv:2106.09685](https://arxiv.org/abs/2106.09685)).

![Horizontal bar chart of GPU memory for finetuning a 65B LLaMA model: more than 780 GB for regular 16-bit finetuning versus 48 GB with QLoRA.](../assets/lora-qlora-adalora-65b-one-gpu/memory.svg)

*Figure 1. GPU memory needed to finetune a 65B model. Source: Dettmers et al., QLoRA (2023), [arXiv:2305.14314](https://arxiv.org/abs/2305.14314). The 780 GB figure is the paper's "more than" lower bound.*

So LoRA "freezes the pre-trained model weights and injects trainable rank decomposition matrices into each layer of the Transformer architecture." You train only those small add-on matrices. The paper's headline numbers, measured against full finetuning of GPT-3 175B with the Adam optimiser: LoRA "can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times," while performing "on-par or better than fine-tuning in model quality" on RoBERTa, DeBERTa, GPT-2 and GPT-3. Because the low-rank update can be merged back into the weights, it adds no extra latency at inference time, unlike earlier adapter methods.

What LoRA does *not* do on its own is shrink the frozen base model. You still have to hold all the original weights in GPU memory at 16-bit precision. A 3× memory saving on a 780 GB problem still leaves you far above any single GPU.

## QLoRA: shrink the frozen model, then do LoRA on top

**QLoRA: Efficient Finetuning of Quantized LLMs** (Dettmers, Pagnoni, Holtzman and Zettlemoyer, University of Washington, May 2023) is the paper that actually earns the reel's headline. Its abstract says it "reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance" ([arXiv:2305.14314](https://arxiv.org/abs/2305.14314)).

The idea: keep the base model frozen, but store it in 4-bit precision, and backpropagate gradients through that quantised model into LoRA adapters. Three innovations make it work without losing quality:

- **4-bit NormalFloat (NF4)**, a data type the authors describe as "information theoretically optimal for normally distributed weights" — which neural-network weights roughly are.
- **Double quantisation**, which quantises the quantisation constants themselves to save a bit more memory on average.
- **Paged optimisers**, which handle the memory spikes that would otherwise crash a long training run.

The paper also introduced the Guanaco model family, which it reports reached 99.3% of ChatGPT's performance level on the Vicuna benchmark after 24 hours of finetuning on a single GPU. The authors also caution, in the same abstract, that "current chatbot benchmarks are not trustworthy to accurately evaluate the performance levels of chatbots," so read that number as a 2023 benchmark result, not a general verdict.

## AdaLoRA: spend your parameter budget where it matters

**AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning** (Zhang et al., ICLR 2023) tackles a different problem: quality at a given budget, not memory ([arXiv:2303.10512](https://arxiv.org/abs/2303.10512)).

```mermaid
flowchart TD
  accTitle: What LoRA, QLoRA and AdaLoRA each change
  accDescr: LoRA trains small adapter matrices on a frozen base model. QLoRA additionally stores the frozen base model in 4-bit precision to cut memory. AdaLoRA keeps the adapter idea but allocates the adapter parameter budget by importance.
  W["Frozen pre-trained model"] --> L["LoRA: train small low-rank adapters (far fewer trainable parameters)"]
  W --> Q["QLoRA: store the frozen model in 4-bit (NF4) and train LoRA adapters on top: fixes memory"]
  L --> A["AdaLoRA: give each weight matrix an adapter size by importance: fixes parameter budget"]
```

*Figure 2. Three papers, three different problems: adapter size (LoRA), base-model memory (QLoRA), and where to spend the adapter budget (AdaLoRA).*

Plain LoRA typically gives every weight matrix the same rank — the same size of add-on. AdaLoRA's authors argue that this "overlook[s] the varying importance of different weight parameters." AdaLoRA instead "adaptively allocates the parameter budget among weight matrices according to their importance score," parameterising updates in a singular-value-decomposition form so it can prune the less important parts cheaply. The paper reports "notable improvement over baselines, especially in the low budget settings."

AdaLoRA makes your adapters smarter. It doesn't, by itself, make a 65B model fit on one GPU.

## What the reel got right, and what to clarify

The three papers are correctly named and are the right three to compare. The single-GPU 65B claim is true, with two conditions the reel doesn't show:

1. **It's QLoRA specifically.** The 4-bit quantised base model is what makes 65B fit. LoRA and AdaLoRA alone don't get you there.
2. **"One GPU" means one 48 GB GPU.** That's a data-centre or workstation card, not a typical consumer GPU.

## Choosing between them

A simple way to think about it:

```mermaid
flowchart TD
  accTitle: Choosing LoRA, QLoRA or AdaLoRA
  accDescr: If memory is the constraint, use QLoRA. If you can hold the 16-bit base model and want the simplest option, use LoRA. If you have a tight trainable-parameter budget, consider AdaLoRA.
  S{"What is your main constraint?"}
  S -->|"GPU memory (big model, one card)"| Q["QLoRA"]
  S -->|"Enough memory, want the simplest widely supported method"| L["LoRA"]
  S -->|"Tight trainable-parameter budget"| A["Consider AdaLoRA"]
  Q --> E["Then measure on your own task, not just the paper's benchmark"]
  L --> E
  A --> E
```

*Figure 3. The "choosing between them" advice from this section as a decision tree.*

- **Use LoRA** when you have enough memory to hold the base model at 16-bit and want the simplest, most widely supported method with no inference overhead.
- **Use QLoRA** when memory is the constraint — large models on a single card, or more experiments per GPU. It's LoRA plus a quantised base model.
- **Consider AdaLoRA** when you have a tight trainable-parameter budget and want to allocate it where it helps most.

They aren't mutually exclusive in principle: QLoRA is a way to hold the base model; LoRA and AdaLoRA are ways to shape the adapter. Before combining them, check that your training library supports the combination.

And one general caution that applies to all three: these methods make finetuning cheap enough that it's easy to skip evaluation. Measure on your own task, not just the benchmark in the paper.

## Sources

- [@aiwithdrkrushi reel](https://www.instagram.com/reel/DfwFhfEB2nH/), the prompt for this post
- Hu et al., [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685), arXiv, June 2021
- Dettmers, Pagnoni, Holtzman and Zettlemoyer, [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314), arXiv, May 2023
- Zhang et al., [AdaLoRA: Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning](https://arxiv.org/abs/2303.10512), ICLR 2023
