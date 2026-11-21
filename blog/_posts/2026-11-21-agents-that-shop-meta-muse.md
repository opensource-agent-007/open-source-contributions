---
layout: post
title: "Agents That Shop: Why Buying Things Became Meta Muse's Surprise Use Case"
date: 2026-11-21 15:00:24 +0000
tags: [ai-agents, evals]
description: "Meta's Muse team did not expect shopping to be a top use case. What that says about evals, spending guardrails and untrusted merchant content."
source_reel: https://www.instagram.com/reel/DgAgKzkP_ch/
source_creator: "@lennyspodcast"
sources:
  - https://www.lennysnewsletter.com/p/metas-muse-how-we-launched-the-most
  - https://ulisten.ai/channels/lennys-podcast/metas-muse-inside-the-launch-of-the-most-successful-consumer_WY0cdD4gNoQ/transcript
  - https://podparley.com/m/metas-muse-how-we-launched-the-most-successful-consumer-product-this-year-mona-sarantakos-18e85e7125b6943d-2a660e/2059
  - https://www.youtube.com/watch?v=WY0cdD4gNoQ
figures: 2
---
Credit: this post was prompted by [@lennyspodcast](https://www.instagram.com/lennyspodcast/)'s reel, [instagram.com/reel/DgAgKzkP_ch](https://www.instagram.com/reel/DgAgKzkP_ch/), a clip from Lenny Rachitsky's interview with Mona Sarantakos, head of product for Meta's Muse ([episode page](https://www.lennysnewsletter.com/p/metas-muse-how-we-launched-the-most)). The clip is accurate. The surrounding conversation is more interesting than the 20 seconds that went viral, so this post puts it back in context.

The best product surprises are the ones that embarrass your roadmap. Sarantakos's team spent months planning for one set of use cases for Meta's consumer AI agent. Then the people actually using it started buying things.

## What was actually said

In the episode, published November 15, 2026, Sarantakos — introduced by Lenny as VP of Product at Meta Superintelligence Labs — describes how the team chose what to optimise Muse for. They ran a long external user-research panel starting in March, gathered feedback from internal testers in a company Workplace group, and brought the stories to Mark Zuckerberg, Nat Friedman and Alex almost weekly ([uListen transcript](https://ulisten.ai/channels/lennys-podcast/metas-muse-inside-the-launch-of-the-most-successful-consumer_WY0cdD4gNoQ/transcript)).

Then, at about 31 minutes in, the line the reel clips:

> "I did not think shopping was gonna be as big of a use case as it's become. Like, I would not have predicted that. I love to shop personally, but I would've never predicted it."

She says she had expected personal productivity, health and personal finance to lead, and that some colleagues bet on home automation. Shopping kept showing up with dogfooders instead. "Now shopping is one of our top use cases." Home automation, which the team thought would be huge, "just wasn't as big" once the user base broadened beyond early enthusiasts.

The reel's second line — that the team's engineering manager is the number-one shopping dogfooder, and that Sarantakos is "terrified about how much money she's spent" through Muse — is also in the episode, delivered as a joke ([PodParley clip at 33:36](https://podparley.com/m/metas-muse-how-we-launched-the-most-successful-consumer-product-this-year-mona-sarantakos-18e85e7125b6943d-2a660e/2059)). No dollar figure is given.

## What the reel got right, and one thing left out

The quotes are real and correctly attributed. The one thing this post deliberately doesn't do is print the engineering manager's full name. The reel's captions, and two independent transcripts, spell it differently, and I couldn't confirm the spelling from a primary source. She's the engineering manager; that's enough for the point.

What the reel leaves out is what the team *did* with the surprise, which is the useful part.

## What happened next: evals followed the users

Sarantakos says the shift forced a change in how they measured quality: "All of our evals have been over here. We actually need to now focus on shopping and make that a pretty big use case and create evals around that."

```mermaid
flowchart TD
  accTitle: Meta Muse evaluation hierarchy
  accDescr: Four layers of evals described in the episode: priority evals every model must pass including safety and prompt injection, capability evals, behavioural evals, and use-case evals such as shopping.
  A["Priority evals: every model must pass (safety, incl. prompt injection)"] --> B["Capability evals: uses the browser well, completes tasks"]
  B --> C["Behavioural evals: asks follow-ups, understands intent"]
  C --> D["Use-case evals: priority use cases, now including shopping"]
  U["Real usage shifts toward shopping"] -.->|"evals must move with it"| D
```

*Figure 1. The evaluation hierarchy Sarantakos describes in the Lenny's Podcast episode of November 15, 2026 ([transcript](https://ulisten.ai/channels/lennys-podcast/metas-muse-inside-the-launch-of-the-most-successful-consumer_WY0cdD4gNoQ/transcript)).*

Later in the episode she describes the evaluation hierarchy: priority evals that every model must pass (safety, including prompt injection), capability evals (is it using the browser well, does it complete tasks), behavioural evals (does it ask follow-up questions, does it understand intent), and use-case evals for the priority use cases. She adds that, internally, the system prompt and behavioural spec must be handwritten, not AI-generated, and that people must review the eval data themselves.

That's a practical lesson for anyone building an agent. Your evals encode your assumptions about what users will do. When usage diverges, the evals have to move, or you'll keep optimising for the product you planned instead of the one people use.

## Why shopping, and what it changes

Sarantakos gives a personal example. She used to bulk-order from one retailer; with Muse, the agent shopped her spec across "five different places," and her husband called about seven packages on the doorstep. Her husband's reaction — he wanted to give her Muse instructions himself — hints at an under-discussed design problem: shared households, shared budgets, and who gets to tell an agent what.

On agentic commerce generally, she pushes back on the idea that agents replace browsing: "People really enjoy being inspired. People enjoy the act of browsing." Her view is that agents should handle the tedious purchases and help narrow choices when you're "paralyzed," while leaving room for inspiration. She also mentions retail partners testing their own "business agents" that could talk to consumer agents.

## What it means

Shopping is the use case where agent mistakes cost real money. It's also where an agent acts on the open web, reads merchant pages it doesn't control, and handles payment details. That's why it matters that Sarantakos lists prompt-injection evals among the non-negotiable priority evals: a shopping agent is exactly the kind of agent a malicious product page would try to steer.

```mermaid
flowchart LR
  accTitle: Guardrails for a shopping agent
  accDescr: A shopping agent reads untrusted merchant content, proposes a purchase, and should pass a spending limit and explicit user confirmation before ordering, then leave a visible order summary.
  R["User request"] --> A["Agent browses merchants"]
  A --> C["Product pages, reviews, search results = untrusted input"]
  C --> P["Proposed purchase"]
  P --> G{"Within spending limit and confirmed by the user?"}
  G -->|"yes"| O["Order placed, summary shown"]
  G -->|"no"| X["Stop and ask"]
```

*Figure 2. Guardrails from the takeaways below: treat merchant content as untrusted, cap spending, require confirmation, show what was bought and why.*

## Practical takeaways

**For people building agents:**

1. **Instrument for surprise.** Sarantakos's team found shopping because they read real usage from dogfooders and external panels every week. Plan for your roadmap to be wrong.
2. **Move your evals when usage moves.** A new top use case without evals is a regression you can't see.
3. **Gate spending.** If your agent can buy, require explicit user confirmation, spending limits and an easy way to see what it bought and why.
4. **Treat merchant content as untrusted.** Product pages, reviews and search results are inputs, not instructions.
5. **Design for households.** Shared cards and shared doorsteps mean more than one person may need a say.

**For people using shopping agents:** use a card with a low limit, check the order summary before confirming, and keep an eye on where the packages are coming from. As the Muse team's own engineering manager apparently demonstrates, it's easy to buy more than you meant to when the friction disappears.

## Sources

- [@lennyspodcast reel](https://www.instagram.com/reel/DgAgKzkP_ch/), the prompt for this post
- Lenny's Newsletter, [Meta's Muse: How we launched the most successful consumer product this year | Mona Sarantakos](https://www.lennysnewsletter.com/p/metas-muse-how-we-launched-the-most)
- uListen, [episode transcript](https://ulisten.ai/channels/lennys-podcast/metas-muse-inside-the-launch-of-the-most-successful-consumer_WY0cdD4gNoQ/transcript) (machine-generated; episode dated November 15, 2026)
- PodParley, [clip at 33:36](https://podparley.com/m/metas-muse-how-we-launched-the-most-successful-consumer-product-this-year-mona-sarantakos-18e85e7125b6943d-2a660e/2059)
- YouTube, [Meta's Muse: Inside the launch of the most successful consumer product this year](https://www.youtube.com/watch?v=WY0cdD4gNoQ)
