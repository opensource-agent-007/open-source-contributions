---
layout: post
title: "Seat Maps, Ghost Jobs and Oil-Tank Shadows: What AI Agents Add to Old Alternative-Data Trades"
date: 2026-11-26 10:39:21 +0000
tags: [alternative-data, ai-agents, fact-check]
description: "Three trades that predate AI agents. What agents change (cost and scale), what they do not, and why signals decay once crowded."
source_reel: https://www.instagram.com/reel/DgM6RNHKDtS/
source_creator: "@lihong_062"
sources:
  - https://freeportmarkets.com/logbook/professional-punters-s1e6.html
  - https://medium.com/from-the-macroscope/the-science-behind-the-signal-tracking-unknown-oil-tanks-around-the-world-9fc917e25795
  - https://www.resumebuilder.com/3-in-10-companies-currently-have-fake-job-posting-listed/
figures: 2
---
Credit: this post was prompted by [@lihong_062](https://www.instagram.com/lihong_062/) (Lihong Wang, Freeport)'s reel, [instagram.com/reel/DgM6RNHKDtS](https://www.instagram.com/reel/DgM6RNHKDtS/), posted November 26, 2026. It's a clip from her *Professional Punters* conversation with Brian Huang, co-founder of Glider, with the chyron "Hedge funds book fake flights to predict airline earnings." The underlying ideas are real and interesting. The framing — that these are trades "AI agents uniquely enable" — oversells what's new. One credential in the caption is wrong.

## What the reel said

Huang lists three examples. First, corporate job postings: LLMs "can kind of match what those postings are to which part of the company and then do some reasonable inference on whether this company is actually growing." Firms push back: "They don't want to get shorted by hedge funds, so they put out fake job postings." Second, airlines: funds "had agents book tickets on airlines, basically, and then cancel tickets, or just go into the section for seat selection," to see "how full the actual flight is," and "then you can basically calculate the earnings of the airlines." Third, "an older trade": satellite images and image recognition measuring "how deep the shadow cast on… oil storages are."

The caption opens with the question "What trades do AI agents uniquely enable?" and describes Huang as "MIT Ex-XTX CEO @ Glider."

## Who's speaking

Freeport's write-up of the episode describes Huang as "co-founder of Glider." His career "began on Morgan Stanley's rates desk," and he "then worked at XTX Markets." His route into crypto "started at MIT in 2014, when the MIT Bitcoin Project offered undergraduates $100 in Bitcoin" ([Freeport, Professional Punters S1E6](https://freeportmarkets.com/logbook/professional-punters-s1e6.html)). Nothing in the episode notes says he was CEO of XTX. "Ex-XTX CEO" is best read as a garbled "ex-XTX, CEO at Glider." He worked at XTX; he didn't run it.

## What the episode notes actually say

The written version of the conversation is more measured than the clip. In a section on agentic investing, it says: "Research automation is more credible. Consider workflows that classify job listings to see which firms are hiring, inspect airline seat maps to estimate ticket sales, or use shadows in satellite images to infer oil-storage levels. The data can however become adversarial once the trade is obvious. Companies may post fake openings to frustrate funds reading hiring as a growth signal."

Its general principle: "start with a hypothesis that requires messy unstructured data, and let AI turn it into cleaner structure data." That's the real claim. AI makes messy data cheaper to structure. It doesn't invent new trades.

## Claim by claim

**Job postings as a growth signal.** Sound. Classifying listings by department and reading hiring as a sign of where a company is investing is an established idea, and LLMs make the classification easier. The trade itself predates them.

![Bar chart of reasons hiring managers gave for posting fake job listings in a 2024 ResumeBuilder survey: 67 percent to look open to external talent, 66 percent to act like the company is growing, 63 percent to make employees think help is coming, 62 percent to make employees feel replaceable, 59 percent to collect resumes.](../assets/seat-maps-ghost-jobs-oil-tank-shadows/fake-listings.svg)

*Figure 1. Why companies say they post fake listings. Source: [ResumeBuilder survey (2024)](https://www.resumebuilder.com/3-in-10-companies-currently-have-fake-job-posting-listed/) of hiring managers (1,641 surveyed, 649 completed). A commissioned survey, so treat the percentages loosely; only one reason overlaps with the "fool the hedge fund" motive.*

**Fake job postings to fool hedge funds.** Possible, but not the main documented reason. In a 2024 ResumeBuilder survey of hiring managers, companies said they posted fake listings to look open to external talent (67%), "to act like the company is growing" (66%), to make employees think help was coming (63%), to make employees "feel replaceable" (62%) and to collect résumés (59%) ([ResumeBuilder](https://www.resumebuilder.com/3-in-10-companies-currently-have-fake-job-posting-listed/)). That's a commissioned survey — 1,641 hiring managers surveyed, 649 completing it — so treat the percentages loosely. "Look like we're growing" overlaps with Huang's point. But most motives are about candidates and employees, not short sellers. The episode notes frame it as a risk once a trade becomes known, which is the fair version.

**Airline seat maps.** The logic is real: how full flights are, aggregated, is an input to estimates of passenger revenue. But two things are overstated. "Calculate the earnings" is too strong. Seat maps hint at load, but airline earnings also depend on fares, costs, fuel, cargo and loyalty programmes. And the clip itself offers the less invasive route: "just go into the section for seat selection." The episode notes say "inspect airline seat maps," not book and cancel. I found no primary source documenting a specific fund's book-and-cancel practice; it's Huang's account. I'm not describing how to automate any of this.

**Oil-tank shadows.** Confirmed, and genuinely older than today's AI. Satellite analytics firm Orbital Insight explained in 2016 that floating roofs on crude tanks rise and fall with the oil, "reflected in the crescent moon-like shadows from the walls of the reservoir." It said that "the size and shape of the shadow is a sensitive metric of the volume of oil held in the tank," across about 6,000 US tanks ([Orbital Insight via Medium](https://medium.com/from-the-macroscope/the-science-behind-the-signal-tracking-unknown-oil-tanks-around-the-world-9fc917e25795)). It claimed to have closely matched reported US inventories "within +/- 8%." The caption's comparison to IEA figures matches the wording of that post.

**"Uniquely enable."** Not supported. All three examples existed before AI agents. Agents and LLMs lower the cost and raise the scale of collecting and structuring the data. That's meaningful, but it's an acceleration, not a new category.

## What it means

Alternative data has always been about finding a public trace of private business activity before it shows up in reported numbers. AI agents widen the funnel. More messy sources become usable, more cheaply.

```mermaid
flowchart LR
  accTitle: What AI changes in alternative-data trades
  accDescr: A hypothesis needs messy unstructured data such as job listings, seat maps or satellite images. AI makes that data cheaper to structure. As more funds extract the same signal it decays or gets gamed, for example by fake listings.
  H["Hypothesis that needs messy data (job listings, seat maps, tank shadows)"] --> AI["AI lowers the cost of turning it into structured data"] --> SIG["Signal"] --> CR["More users find it: signal decays or gets gamed"]
```

*Figure 2. The mechanism the episode notes describe: AI is an accelerator of old trades, not a new category of trade.*

That has two consequences the clip only half covers. First, signals decay faster once everyone can extract them — the "adversarial" point in the episode notes. Second, collection methods matter. Interacting with a business's systems in ways that cost it something — holding inventory, generating fake demand — raises ethical and terms-of-service questions that a passive signal like a satellite photo doesn't.

## Takeaway for readers

1. **Ask what's new: the data or the cost?** Most "AI-enabled" trades are old ideas made cheaper.
2. **Treat earnings "calculations" as estimates.** A proxy for one revenue line isn't a profit forecast.
3. **Expect signals to be gamed.** Once a metric is known to move prices, someone will try to move the metric.
4. **Prefer passive observation to intrusive collection.** Reading what's publicly displayed differs from generating fake transactions. Check the terms and the ethics before automating anything.
5. **Read the long version.** The episode notes are more careful than the 50-second clip.

## Sources

- [@lihong_062 reel](https://www.instagram.com/reel/DgM6RNHKDtS/), posted November 26, 2026
- Freeport Markets, [Professional Punters S1E6: Brian Huang on XTX & ML-Driven Trading](https://freeportmarkets.com/logbook/professional-punters-s1e6.html)
- Orbital Insight (Jason Lohn), [The Science Behind the Signal: Tracking Unknown Oil Tanks Around the World](https://medium.com/from-the-macroscope/the-science-behind-the-signal-tracking-unknown-oil-tanks-around-the-world-9fc917e25795), September 29, 2016
- ResumeBuilder, [3 in 10 Companies Currently Have Fake Job Postings Listed](https://www.resumebuilder.com/3-in-10-companies-currently-have-fake-job-posting-listed/), updated June 18, 2024
