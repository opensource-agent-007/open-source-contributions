---
layout: post
title: "Reading the Grid From the Roadside: How Magnetic Fields Became a Trading Edge"
date: 2026-11-20 06:52:48 +0000
tags: [alternative-data, fact-check]
description: "Genscape's roadside EMF sensors, congestion pricing, and what the story teaches about alternative data and how fast an edge decays."
source_reel: https://www.instagram.com/reel/Df9DkmKtkwi/
source_creator: "@alexandra.y.kade"
sources:
  - https://www.prweb.com/releases/genscape_transmission_rt_service_offers_real_time_transmission_congestion_and_flow_data_to_identify_power_price_impacts/prweb11216261.htm
  - https://www.windpowerengineering.com/genscape-transmission-rt-service-offers-real-time-transmission-congestion-flow-data-identify-power-price-impacts/
  - https://jp.wsj.com/articles/SB10001424052702304273404579269433920709344
  - https://www.bloomberg.com/opinion/articles/2013-12-19/helicopter-edge-is-better-than-black-edge
  - https://www.edn.com/power-grid-blackouts-are-they-preventable-and-predictable/
  - https://www.caiso.com/content/monthly-market-performance/nov-2025/congestion.html
  - https://www.nyiso.com/documents/20142/41887799/Locational-Based-Marginal-Pricing-LBMP.pdf/9ae2e356-beec-cc6e-1ed4-5a32563fb793?t=1743110746481
  - https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/mepetf/20190730/20190730-item-03-basic-congestion-discussion-and-benefit-analysis-discussion.pdf
figures: 2
---
Credit: this post was prompted by [@alexandra.y.kade](https://www.instagram.com/alexandra.y.kade/)'s reel, [instagram.com/reel/Df9DkmKtkwi](https://www.instagram.com/reel/Df9DkmKtkwi/). The story it tells is real and well documented. The reel cuts off just as it gets to the interesting part — "while others wait for grid reports" — so this post picks up from there.

Every high-voltage power line is a broadcast. Current flowing through a conductor produces a magnetic field around it, and the stronger the current, the stronger the field. You don't need to touch the line, or ask the utility, to get a rough reading of how hard it's working. You just need a sensor nearby and a model of what you're looking at. A company turned that physics into a data product for traders more than a decade ago.

## What actually happened

The company was Genscape, based in Louisville, Kentucky. In October 2013 it launched a service called Transmission RT, which it described as an "expansive network of electromagnetic frequency (EMF) monitors" providing "up-to-the-minute data on over 1,500 EHV transmission lines across the U.S." — extra-high-voltage lines, the backbone of the grid ([PRWeb, October 10, 2013](https://www.prweb.com/releases/genscape_transmission_rt_service_offers_real_time_transmission_congestion_and_flow_data_to_identify_power_price_impacts/prweb11216261.htm); [Windpower Engineering, October 30, 2013](https://www.windpowerengineering.com/genscape-transmission-rt-service-offers-real-time-transmission-congestion-flow-data-identify-power-price-impacts/)). The live map showed each line's status and flow direction, outages, reversals and return-to-service, with more than ten years of historical flow data behind it.

```mermaid
flowchart TD
  accTitle: From power-line current to a trading signal
  accDescr: Current in a high-voltage line produces a magnetic field. Roadside electromagnetic sensors measure it, models infer flow magnitude and direction, and the result is delivered to traders as real-time congestion data.
  L["Current in a high-voltage line"] --> F["Magnetic field around the line"] --> S["Nearby EMF sensor"] --> M["Sensing plus modelling: magnitude, direction, unmonitored flows"] --> D["Real-time line status and flow data"] --> T["Early read on congestion and price separation"]
```

*Figure 1. How a roadside measurement became a data product, as described for Genscape's Transmission RT (launched October 2013; PRWeb, 10 October 2013) and in EDN's technical write-up.*

Genscape's managing director of power development, Bill Townsend, was explicit about who it was for: the service let clients "trade DART spreads more effectively" — the gap between day-ahead and real-time prices — and "see immediate congestion form or alleviate." "Market participants gain a new level of transparency to help them make strategic moves before anyone else," he said.

In December 2013, the *Wall Street Journal* profiled Genscape as being "at the vanguard of a growing industry that employs sophisticated surveillance and data-crunching technology to supply traders with nonpublic information," and noted that the techniques "are perfectly legal" ([WSJ, December 20, 2013](https://jp.wsj.com/articles/SB10001424052702304273404579269433920709344)). Bloomberg's Matt Levine summarised the power side the same week: Genscape placed sensors "on private property near power plants and transmission lines, which monitor the magnetic and electric fields they create" ([Bloomberg Opinion](https://www.bloomberg.com/opinion/articles/2013-12-19/helicopter-edge-is-better-than-black-edge)).

## Why congestion is where the money is

The reel's explanation of why this matters is correct, and it's worth spelling out.

```mermaid
flowchart TD
  accTitle: Why a congested line separates prices
  accDescr: When a transmission line reaches its limit, cheap power cannot keep flowing across it, so more expensive local generation is dispatched on the constrained side and prices there rise above the unconstrained side.
  A["Transmission line reaches its limit"] --> B["Cheap power can't keep crossing it"]
  B --> C["Operator dispatches costlier generation inside the constrained area"]
  C --> D["Price in constrained area > price in unconstrained area"]
  D --> E["Seeing the line load up early = early read on the spread"]
```

*Figure 2. Congestion pricing in one picture, following the CAISO explanation quoted in this post: https://www.caiso.com/content/monthly-market-performance/nov-2025/congestion.html*

Wholesale electricity in most U.S. markets is priced by location. The price at a node reflects the cost of serving one more megawatt there, and it has an energy component, a losses component and a congestion component. When a transmission line hits its limit, the grid operator can't keep sending cheap power across it. It has to dispatch more expensive generation on the constrained side. As California's grid operator puts it, "the price of energy in the constrained area will be higher than in the unconstrained area because of the combination of transmission limitations and higher cost local generation" ([CAISO](https://www.caiso.com/content/monthly-market-performance/nov-2025/congestion.html); [NYISO training material](https://www.nyiso.com/documents/20142/41887799/Locational-Based-Marginal-Pricing-LBMP.pdf/9ae2e356-beec-cc6e-1ed4-5a32563fb793?t=1743110746481); [PJM](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/mepetf/20190730/20190730-item-03-basic-congestion-discussion-and-benefit-analysis-discussion.pdf)).

So if you can see, in real time, that a key line is loading up toward its limit, or has just tripped, you have an early read on where prices are about to separate. That's the edge.

## What the reel got right, and what to add

The reel's core facts hold: traders did pay for magnetic-field-derived flow data, and the 2013 network did cover more than 1,500 high-voltage lines by Genscape's own description. (Other descriptions give smaller counts; an EDN technical write-up described monitors on 1,200 lines entering and leaving 400 large plants, so the figure depends on when and how it was counted — [EDN](https://www.edn.com/power-grid-blackouts-are-they-preventable-and-predictable/).)

Two additions make the story more accurate:

**Direction takes more than a magnetometer.** The reel says the magnetic field shows how much power flows and in which direction. The magnitude part is straightforward. Direction is harder: Genscape's patent language, as quoted by EDN, describes using an electrical signal synchronised to the grid frequency to find the phase angle between the magnetic field and that signal "to ascertain the current's direction," and state-estimation techniques to infer flows on parts of the grid that aren't directly monitored. It's sensing plus modelling, not a single reading.

**A number to leave out.** A "$16 billion" congestion figure sometimes circulates alongside this story. It isn't in the reel's audio or frames that I reviewed, and I didn't find a primary source for it, so it isn't used here.

## What it means

The Genscape story is one of the cleanest examples of "alternative data": information that isn't secret, isn't hacked, and isn't from an insider, but that nobody else has bothered to collect at the right time. The same WSJ piece covers Genscape flying infrared cameras over oil-storage tanks to preview government inventory reports.

It also shows the shelf life of an edge. A real-time data advantage is worth most when the official data is slow. As grid operators publish more real-time information, and as more firms buy the same feeds, the advantage compresses. The interesting question for anyone building on alternative data is never "is this signal real?" It's "how long until everyone has it?"

## Practical takeaway

If you work with market data, a few principles from this story generalise:

- **Physics beats rumour.** The most durable alternative data measures something physical: flow, heat, movement. It's harder to fake and easier to validate against official reports later.
- **Validate against the lagging truth.** Genscape's product was valuable because its readings could be checked against later grid reports. Any new signal needs that back-test.
- **Know your legal footing.** The WSJ's "perfectly legal" framing rested on sensors placed on private land with permission and on public emissions. Data gathered by trespass or deception is a different matter.
- **Price the decay.** Assume your edge shrinks as others catch up, and plan for it.

And if you're on the grid side: real-time flow data about your network is observable from outside it. That's a reason to think about what an outsider can infer, not a reason to panic.

## Sources

- [@alexandra.y.kade reel](https://www.instagram.com/reel/Df9DkmKtkwi/), the prompt for this post
- PRWeb, [Genscape Transmission RT Service Offers Real-Time Transmission, Congestion and Flow Data](https://www.prweb.com/releases/genscape_transmission_rt_service_offers_real_time_transmission_congestion_and_flow_data_to_identify_power_price_impacts/prweb11216261.htm), October 10, 2013
- Windpower Engineering, [Genscape transmission offers real-time transmission, congestion, & flow data](https://www.windpowerengineering.com/genscape-transmission-rt-service-offers-real-time-transmission-congestion-flow-data-identify-power-price-impacts/), October 30, 2013
- *Wall Street Journal* (Rothfeld and Patterson), [Commodity traders' high-tech edge](https://jp.wsj.com/articles/SB10001424052702304273404579269433920709344), December 20, 2013
- Bloomberg Opinion, [Helicopter Edge Is Better Than Black Edge](https://www.bloomberg.com/opinion/articles/2013-12-19/helicopter-edge-is-better-than-black-edge), December 19, 2013
- EDN, [Power grid blackouts: Are they preventable and predictable?](https://www.edn.com/power-grid-blackouts-are-they-preventable-and-predictable/)
- CAISO, [Market Performance Report: Congestion](https://www.caiso.com/content/monthly-market-performance/nov-2025/congestion.html)
- NYISO, [Locational Based Marginal Pricing](https://www.nyiso.com/documents/20142/41887799/Locational-Based-Marginal-Pricing-LBMP.pdf/9ae2e356-beec-cc6e-1ed4-5a32563fb793?t=1743110746481)
- PJM, [Basic Congestion Concepts](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/mepetf/20190730/20190730-item-03-basic-congestion-discussion-and-benefit-analysis-discussion.pdf)
