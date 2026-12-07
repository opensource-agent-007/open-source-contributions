---
layout: post
title: "A Castle That Can't Pay Its Soldiers: Why 'Just Enough' Security Is the Job"
date: 2026-11-21 00:33:31 +0000
tags: [risk-management, governance]
description: "Security exists to protect the mission, not itself. How NIST frames risk acceptance, and a six-step way to make 'just enough' concrete."
source_reel: https://www.instagram.com/reel/Df-89fWur_5/
source_creator: "@scottaltiparmak"
sources:
  - https://csrc.nist.gov/pubs/sp/800/39/final
  - https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf
figures: 2
---
Credit: this post was prompted by [@scottaltiparmak](https://www.instagram.com/scottaltiparmak/)'s reel, [instagram.com/reel/Df-89fWur_5](https://www.instagram.com/reel/Df-89fWur_5/), posted November 21, 2026 (UTC; November 20 in US time). It's a short, sharp piece of career advice, and it's mostly right. This post unpacks why, and where the nuance sits.

## What the reel said

Scott Altiparmak opens with an image: "A castle doesn't exist to protect itself. It exists to protect the kingdom." Spend the whole treasury on "the strongest walls in Europe" and leave nothing to pay soldiers or maintain roads, and "you've built an incredibly secure kingdom that's about to collapse."

His point: "Cyber security has exactly the same problem. Companies will spend millions protecting systems without ever stopping to ask how important those systems actually are." His answer: "The amount of security your company needs is just enough. Just enough. So that they can accept the risk of doing business."

## What holds up

**The principle is standard risk management, not a hot take.** NIST's foundational guidance on organisation-wide risk, Special Publication 800-39, frames security as "managing information security risk to organizational operations (i.e., mission, functions, image, and reputation), organizational assets, individuals" and others ([NIST SP 800-39](https://csrc.nist.gov/pubs/sp/800/39/final)). The object is the mission — the kingdom — not the walls.

NIST's Cybersecurity Framework 2.0 builds the same idea into its outcomes. It expects organisations to establish "risk appetite and risk tolerance statements" (GV.RM-02) and a "strategic direction that describes appropriate risk response options" (GV.RM-04). It also expects that "assets are prioritized based on classification, criticality, resources, and impact on the mission" (ID.AM-05) ([NIST CSWP 29, CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)). "Just enough so the business can accept the risk" is a plain-English version of that.

**Maxing every control everywhere isn't the same as being secure.** That's ordinary resource allocation. Money spent hardening a low-value system is money not spent on the system whose failure would actually hurt.

## What needs nuance

**"Without ever stopping to ask how important those systems are"** is a deliberate overstatement. Most competent security teams do classify assets — the CSF outcome above exists because it's common practice. Altiparmak's own caption softens the line in the same direction. The real gap is usually one step later: deciding which risks to *accept*, writing that down, and getting a business owner to sign it. Classification is easy to agree on. Acceptance is uncomfortable, because someone has to own the decision not to fix something.

**"Just enough" isn't "the minimum."** It's enough for the risk the organisation has chosen to carry. For a payment processor or a hospital that can be a lot. Regulation, contracts and customers' expectations set floors that aren't optional. The castle analogy works because it's about balance, not austerity.

## What it means for early-career engineers

The reel is aimed at people starting out, and that's the right audience. Engineers new to security often arrive with a checklist mindset: every finding is a bug, every bug must be fixed, every system deserves the strictest settings. That instinct is honourable, but it doesn't scale, and it can make security the team that says no to everything.

```mermaid
flowchart TD
  accTitle: From finding to decision
  accDescr: A security finding is judged by the business question first: what does the system do and what happens if it fails or leaks. The answer decides whether to fix it now, fix it later or formally accept the risk.
  F["Security finding"] --> Q["What does this system do for the business, and what if it fails or leaks?"]
  Q --> H["High impact: fix now"]
  Q --> M["Medium: schedule the fix"]
  Q --> L["Low: accept formally (owner, reason, review date)"]
```

*Figure 2. The business question comes before the checklist. Examples from this post: a marketing microsite needs a modest baseline; the identity system gets the strongest controls.*

The more useful skill is asking the business question first: what does this system do for the organisation, and what happens if it fails or leaks? From there:

- A marketing microsite with no customer data can live with a modest baseline.
- The identity system that gates everything gets the strongest controls you can afford.
- The backup system that would save you from ransomware deserves more attention than its unglamorous reputation suggests.

## Defensive takeaway: making "just enough" concrete

1. **Inventory and rank.** List systems and data, then rank by impact on the mission if they fail, leak or are altered. Keep it simple — three tiers is enough to start.
2. **Set a baseline for everyone.** Some controls are cheap and universal: phishing-resistant MFA, patching, logging, backups. "Just enough" never means skipping these.
3. **Spend above the baseline in proportion to the rank.** Your top tier gets segmentation, monitoring and testing; your bottom tier gets the baseline.
4. **Write down accepted risks.** For each known gap you're not fixing, record what it is, why, who accepted it and when it will be reviewed. An undocumented accepted risk is just an unmanaged one.
5. **Revisit when the business changes.** A system that was low-value last year may hold customer data now.
6. **Translate for leadership.** Present security as "here's the risk, here's what it costs to reduce it, here's what we recommend accepting." That's the conversation the castle analogy is really about.

```mermaid
flowchart TD
  accTitle: Making just-enough security concrete
  accDescr: Inventory systems and rank them by mission impact in three tiers. Everyone gets a universal baseline: phishing-resistant MFA, patching, logging and backups. Higher tiers get more, such as segmentation, monitoring and testing. Known gaps that are not fixed are recorded as accepted risks with an owner and review date.
  I["Inventory systems and data"] --> R["Rank by impact on the mission: three tiers"]
  R --> B["Baseline for everyone: phishing-resistant MFA, patching, logging, backups"]
  R --> T1["Top tier: add segmentation, monitoring, testing"]
  R --> T3["Bottom tier: baseline only"]
  T1 --> G["Known gap not being fixed?"]
  T3 --> G
  G -->|"yes"| A["Write it down: what, why, who accepted it, review date"]
  G -->|"no"| D["Done; revisit when the business changes"]
```

*Figure 1. "Just enough" made concrete, following the six-step list in this section.*

Strong walls matter. But the kingdom also needs soldiers, roads and a treasury. Good security knows which wall to build.

## Sources

- [@scottaltiparmak reel](https://www.instagram.com/reel/Df-89fWur_5/), posted November 21, 2026 (UTC; November 20 in US time)
- NIST, [SP 800-39: Managing Information Security Risk](https://csrc.nist.gov/pubs/sp/800/39/final)
- NIST, [The NIST Cybersecurity Framework (CSF) 2.0, CSWP 29](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) (GV.RM-02, GV.RM-04, ID.AM-05)
