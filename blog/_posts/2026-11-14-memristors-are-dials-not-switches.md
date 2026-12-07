---
layout: post
title: "Memristors Are Dials, Not Switches: A Plain-English Primer"
date: 2026-11-14 15:22:50 +0000
tags: [hardware, ai-research]
description: "What memristors and neuromorphic chips are, why 2,048 conductance levels matter, and three questions to cut through the hype."
source_reel: https://www.instagram.com/reel/DfuhK9XAF9y/
source_creator: "@the.chip.designer"
sources:
  - https://www.nature.com/articles/s41586-023-05759-5
  - https://www.eetimes.com/analog-ai-accelerator-startup-raises-30m/
  - https://old.hotchips.org/hc30/2conf/2.05_Mythic_Mythic_Hot_Chips_2018_V5.pdf
  - https://www.intel.com/content/www/us/en/newsroom/news/intel-builds-worlds-largest-neuromorphic-system.html
  - https://newsreleases.sandia.gov/artificial_neuron/
  - https://www.datacenterdynamics.com/en/news/intel-unveils-115bn-neuron-neuromorphic-system-hala-point/
  - https://www.newscientist.com/article/2426523-intel-reveals-worlds-biggest-brain-inspired-neuromorphic-computer/
figures: 3
---
Credit: this post was prompted by [@the.chip.designer](https://www.instagram.com/the.chip.designer/)'s reel, [instagram.com/reel/DfuhK9XAF9y](https://www.instagram.com/reel/DfuhK9XAF9y/). The creator is exploring memristors in public and says they'll share what they learn, which is a good instinct. The reel gets the core physics right and two numbers-and-framing details wrong. Here is the plain-English version, with the corrections.

## The one-sentence idea

A memristor is a circuit element whose resistance depends on what has flowed through it before, and which keeps that resistance when the power is off. Push a small voltage pulse through it and its conductance shifts a little; push another and it shifts again. That makes it a tiny, non-volatile dial rather than a switch. The reel describes exactly this: multiple states, non-volatile memory, and a gradual change in conductance with each pulse.

## Why a dial is interesting for AI

Neural networks are mostly multiplication and addition: inputs times weights, summed up. In a conventional chip, the weights sit in memory and get shuttled to the processor billions of times. Moving that data costs much of the energy.

```mermaid
flowchart TD
  accTitle: Conventional chip versus in-memory computing
  accDescr: In a conventional chip, weights are fetched from memory and moved to a processor. In an in-memory memristor array the input voltage is applied directly and the weights are stored as conductances, so currents add up where the data lives.
  subgraph A["Conventional chip"]
    M["Memory holds weights"] -->|"weights shuttled billions of times"| P["Processor multiplies and adds"]
  end
  subgraph B["Memristor array (in-memory computing)"]
    V["Input as voltage"] --> G["Weight = device conductance"] --> S["Currents on a shared wire sum up"]
  end
```

*Figure 1. Where the arithmetic happens. In a conventional design the weights travel to the processor; in a memristor array the weight is the device's conductance, so Ohm's law and wire-summed currents do the multiply-add where the data is stored (concept as described in this post).*

If the weight *is* the conductance of a device, physics does the arithmetic. Apply the input as a voltage, Ohm's law gives you a current proportional to input times conductance, and currents on a shared wire add themselves up. Compute happens where the data is stored. That's the "in-memory computing" pitch, and it's why memristors keep showing up in AI hardware research.

The reel also mentions spiking neural networks. These are networks where neurons communicate with discrete pulses over time, closer to how biological neurons fire, rather than passing continuous numbers at every step. A device whose state nudges with each pulse is a natural fit for a synapse in that kind of network. That is a real and active research area ([Nature, 2023](https://www.nature.com/articles/s41586-023-05759-5)).

## What the reel got wrong

**"Memristors can have even 24 states."** This undersells the field badly. In March 2023, a team led by J. Joshua Yang reported in *Nature* "2,048 conductance levels achieved with memristors in fully integrated chips with 256 × 256 memristor arrays monolithically integrated on CMOS circuits in a commercial foundry" ([Rao et al., Nature 615, 2023](https://www.nature.com/articles/s41586-023-05759-5)). The paper's point is that many distinguishable levels are needed so that weights trained in the cloud can be programmed precisely into devices at the edge. "Thousands of levels, in a foundry-made chip" is the more accurate and more exciting number.

![Horizontal bar chart on a log scale comparing 24 conductance levels claimed in the video with 2,048 levels reported in Nature in 2023.](../assets/memristors-are-dials-not-switches/levels.svg)

*Figure 2. Levels per device: the number claimed in the video versus the 2,048 conductance levels reported on 256 × 256 memristor arrays integrated on CMOS in a commercial foundry. Source: Rao et al., Nature 615 (2023), https://www.nature.com/articles/s41586-023-05759-5. Log scale.*

**"Transistors only have a binary on/off switch."** Digital logic *uses* transistors as switches, but a transistor is an analog device: the current through it varies continuously with the voltage on its gate. Analog AI chips already exploit this. Mythic, for example, stores an 8-bit weight in a single flash transistor, effectively turning it into a variable resistor, and does multiply-accumulate in the analog domain ([EE Times, 2019](https://www.eetimes.com/analog-ai-accelerator-startup-raises-30m/); [Mythic, Hot Chips 2018](https://old.hotchips.org/hc30/2conf/2.05_Mythic_Mythic_Hot_Chips_2018_V5.pdf)). The honest comparison isn't "two states versus many." It's which device gives you dense, stable, precisely programmable analog states at low energy, and memristors are one strong candidate among several.

**"Autonomous robots like Optimus create a requirement for memristors."** I found no source that Tesla's Optimus robot uses or requires memristors. It's reasonable to argue that robots, which need to run perception and control on a battery, would benefit from more efficient edge AI hardware. But "would benefit from" is an opinion, not a requirement, and this post doesn't attach the claim to a specific product.

## "Neuromorphic" doesn't mean "memristor" (yet)

It's easy to read neuromorphic news and assume memristors are already in it. Intel's Hala Point is a useful counterexample. Announced in April 2024 as the world's largest neuromorphic system and deployed at Sandia National Laboratories, it packs 1.15 billion artificial neurons across 1,152 Loihi 2 research processors ([Intel](https://www.intel.com/content/www/us/en/newsroom/news/intel-builds-worlds-largest-neuromorphic-system.html); [Sandia](https://newsreleases.sandia.gov/artificial_neuron/)). Those chips are produced on Intel's ordinary Intel 4 process node ([DCD](https://www.datacenterdynamics.com/en/news/intel-unveils-115bn-neuron-neuromorphic-system-hala-point/)); it is a spiking architecture built from conventional transistors, not memristors. Intel itself calls Hala Point a research prototype, and Intel's Mike Davies told *New Scientist* that the software needed to map real problems onto neuromorphic hardware has been "such a limiting factor" ([New Scientist](https://www.newscientist.com/article/2426523-intel-reveals-worlds-biggest-brain-inspired-neuromorphic-computer/)).

So the field has two threads that sometimes get blurred:

- **Neuromorphic architecture:** spiking, event-driven designs that can be built from ordinary transistors today.
- **Novel devices:** memristors and other analog memories that might make those designs, and in-memory computing generally, denser and more efficient.

## Where this actually stands

Memristive neural networks are still mostly research and early prototypes, not mainstream product silicon. The hard problems are the boring ones: device-to-device variation, drift over time, noise, and how precisely you can program and read each state. That's exactly what the 2,048-level paper tackled; it identified the physics that had limited the number of levels and developed operation protocols to avoid it.

```mermaid
flowchart TD
  accTitle: Three questions to cut through memristor hype
  accDescr: A checklist of three questions for any memristor or neuromorphic claim: how many reliable levels and for how long, was it made in a commercial CMOS foundry, and what workload, energy and baseline are being compared.
  Q["Memristor or neuromorphic claim"] --> Q1{"How many reliable levels, and for how long?"}
  Q1 -->|"no retention or noise data"| D1["Lab demo"]
  Q1 -->|"levels plus retention and noise"| Q2{"Made in a commercial foundry on CMOS?"}
  Q2 -->|"no"| D2["Device paper"]
  Q2 -->|"yes"| Q3{"Which workload, what energy, versus what baseline?"}
  Q3 -->|"'brain-like' only"| D3["Not a benchmark"]
  Q3 -->|"stated and compared"| D4["Worth following"]
```

*Figure 3. The three questions from this section as a decision tree.*

If you're following the space, three questions cut through most hype:

1. **How many reliable levels, and for how long?** A level count without retention and noise data is a lab demo.
2. **Was it made in a commercial foundry, on CMOS?** That's the difference between a device paper and a path to a product.
3. **What workload, at what energy, compared with what baseline?** "Brain-like" is not a benchmark.

The reel's instinct is right: a device that remembers a dial position instead of a bit opens new designs for AI hardware. The numbers are bigger than it said, the transistor is less binary than it said, and the robot link is a hope rather than a fact.

## Sources

- [@the.chip.designer reel](https://www.instagram.com/reel/DfuhK9XAF9y/), the prompt for this post
- Rao, Tang, Wu, Song et al., [Thousands of conductance levels in memristors integrated on CMOS](https://www.nature.com/articles/s41586-023-05759-5), *Nature*, March 29, 2023
- EE Times, [Analog AI Accelerator Startup Raises $30m](https://www.eetimes.com/analog-ai-accelerator-startup-raises-30m/), June 2019
- Mythic, [Analog Computation in Flash Memory for Datacenter-scale AI Inference in a Small Chip](https://old.hotchips.org/hc30/2conf/2.05_Mythic_Mythic_Hot_Chips_2018_V5.pdf), Hot Chips 30, 2018
- Intel, [Intel Builds World's Largest Neuromorphic System](https://www.intel.com/content/www/us/en/newsroom/news/intel-builds-worlds-largest-neuromorphic-system.html), April 17, 2024
- Sandia National Laboratories, [1.15 billion artificial neurons arrive at Sandia](https://newsreleases.sandia.gov/artificial_neuron/), April 17, 2024
- DCD, [Intel unveils 1.15bn neuron neuromorphic system, Hala Point](https://www.datacenterdynamics.com/en/news/intel-unveils-115bn-neuron-neuromorphic-system-hala-point/)
- New Scientist, [Intel reveals world's biggest 'brain-inspired' neuromorphic computer](https://www.newscientist.com/article/2426523-intel-reveals-worlds-biggest-brain-inspired-neuromorphic-computer/)
