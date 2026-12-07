---
layout: post
title: "Benchmark First, Sell Data Later: The Business Model Behind AI-Lab Data Deals"
date: 2026-11-19 18:05:40 +0000
tags: [ai-economics, evals]
description: "A podcast clip claims eight-figure data sales to AI labs. What is unverified, what the market data shows, and why benchmarks are a sales tool."
source_reel: https://www.instagram.com/reel/Df7rx92P8xT/
source_creator: "@oddsonopenpod"
sources:
  - https://open.spotify.com/episode/3WH2hyY0IhMzUWieFCFeWD
  - https://www.trovereport.com/p/maturing-data-market
figures: 2
---
Credit: this post was prompted by [@oddsonopenpod](https://www.instagram.com/oddsonopenpod/)'s reel, [instagram.com/reel/Df7rx92P8xT](https://www.instagram.com/reel/Df7rx92P8xT/), a clip of former Citadel quant researcher Neel Somani on the *Odds on Open* podcast ([episode](https://open.spotify.com/episode/3WH2hyY0IhMzUWieFCFeWD)). The clip makes one big, specific claim that I couldn't verify, and one general observation that the rest of the market backs up. This post separates the two.

The pitch in the clip is attractive, especially to a young, technical audience: you don't need a startup to make money from AI. Build a benchmark, get it noticed, and sell the data behind it to the labs. "You can sell eight figures of data," Somani says. "Literally that's the price that people are quoting."

## What was actually said

The reel is an excerpt from Somani's *Odds on Open* episode, listed on Spotify as "Ex-Citadel Quant on Trading the Most Asymmetric Market," dated June 25. The episode is mostly about power and natural-gas trading. In this clip, he turns to near-term opportunities in AI: "selling data, creating a benchmark, going viral and just selling data for it." He says he has "tried to talk to some of these data vendors," and he closes on career advice — pick up skills that will be "demanded by the labs" in the next six to 12 months, or that are useful applications of what the labs are building.

## What's unverified: "eight figures"

Eight figures means $10 million or more. Somani presents it as a figure vendors are quoting, based on his own conversations. I found no public deal, filing or report that confirms an individual or small team selling a benchmark's data for that much. That doesn't make it false — data deals with AI labs are private — but it should be read as one person's secondhand number, not a market price.

![Log-scale chart of dollar figures: RL environments 200 to 20,000 dollars per task; micro1 company data offers 100,000 to over 1 million dollars per partnership; an unverified claim of 10 million dollars or more for one benchmark's data; and a 10 to 15 billion dollar estimate for the whole expert-data market.](../assets/benchmark-then-data-ai-labs/price-points.svg)

*Figure 1. The quoted numbers sit on very different scales. Per-task and per-partnership prices and the market estimate are from [Trove, 12 October 2026](https://www.trovereport.com/p/maturing-data-market) (citing Epoch AI sources, micro1 and Mercor's CEO); the "eight figures" point is the unverified claim from the clip. micro1's top figure is shown as "$1 million or more".*

The public numbers that do exist point in different directions depending on what's being sold:

- **Reinforcement-learning environments** — simulated workplaces where an agent practises and is graded — sell for roughly $200 to $2,000 per task, with the hardest software tasks up to $20,000, according to people in the business who spoke to Epoch AI, as summarised by Trove ([Trove, October 12, 2026](https://www.trovereport.com/p/maturing-data-market)).
- **Company data:** micro1 has published what it will pay companies for operational data, from $100,000 for a qualified partnership to more than $1 million for data nobody else has, per the same Trove report.
- **The whole expert-data market:** Mercor's CEO put it at $10 billion to $15 billion, which Trove calls "the most concrete estimate anyone in the business has offered."

Those are big numbers for companies with sales teams and expert networks. They don't establish what a solo builder with a viral benchmark can expect.

## What holds up: the benchmark is the sales tool

The more interesting idea in the clip — benchmark first, then sell data — is well supported, just at the company level rather than the individual level.

```mermaid
flowchart TD
  accTitle: The benchmark-then-data loop
  accDescr: A benchmark shows where a lab's model falls short; experts write data aimed at those failures; the lab retrains and tests again, which is the loop Mercor's research team is built around.
  B["Publish a benchmark"] --> F["It shows where a lab's model fails"] --> D["Experts write data aimed at those failures"] --> R["Lab retrains the model"] --> T["Test again on the benchmark"]
  T --> F
```

*Figure 2. The loop described by Trove for Mercor's research team: the benchmark is the sales tool, the fixing data is the product.*

Trove's Brian D'Erario describes "something odd" in autumn 2026: "nearly every big broker released a benchmark." Surge released DAYJOB and sudo L7; Handshake released ATLAS Finance, on which the best of 11 frontier models passed 12% of tasks; Mercor already runs the APEX benchmarks. His explanation: "A benchmark, in other words, is a sales tool. It shows a lab exactly where its model falls short, and the company that wrote the test is in the best position to sell the fix."

Mercor's new research team is built around that loop, per Trove: test a model, find where it fails, have experts write data aimed at those failures, retrain and test again.

So Somani's instinct is right about the mechanism. The question is who captures the value. Trove notes that the expert-data market rests on a very short customer list — The Information found that about 91% of Mercor's first-half revenue came from foundation-model builders, "which in practice means a handful of labs" — and that experts typically keep 60% to 70% of what clients pay.

## What it means

If you're considering this path, a few honest implications:

1. **You're selling to a handful of buyers.** When five labs are the market, a single "no" matters, and pricing power sits with them.
2. **A benchmark is a demo, not a product.** It proves you can find where models fail. The product is the data that fixes it, at quality and volume a lab can use.
3. **Simple labelling is being automated.** Trove reports that TELUS Digital wrote off C$2.1 billion in July, saying its work for big tech customers is "being automated faster than anticipated." The value has moved to expert data and environments.
4. **Data rights matter.** If your benchmark or dataset draws on someone else's content or a company's records, make sure you can actually sell it. Lawsuits over training data are ongoing.

## Practical takeaway

Somani's career advice is the most durable part of the clip: build skills the labs will need in the next six to 12 months. In practice, that currently means domain expertise that models still get wrong, the ability to design evaluations that expose those failures, and the ability to build realistic environments for agents to practise in.

Just treat any specific dollar figure you hear on a podcast — including "eight figures" — as a claim to check, not a business plan.

## Sources

- [@oddsonopenpod reel](https://www.instagram.com/reel/Df7rx92P8xT/), the prompt for this post
- Spotify, [Ex-Citadel Quant on Trading the Most Asymmetric Market - Neel Somani](https://open.spotify.com/episode/3WH2hyY0IhMzUWieFCFeWD), *Odds on Open*, June 25
- Trove (Brian D'Erario), [Maturing Data Market](https://www.trovereport.com/p/maturing-data-market), October 12, 2026
