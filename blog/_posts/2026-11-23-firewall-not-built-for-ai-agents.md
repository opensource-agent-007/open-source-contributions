---
layout: post
title: "Your Firewall Wasn't Built for AI Agents: Understand First, Then Control"
date: 2026-11-23 21:04:26 +0000
tags: [ai-agents, agent-security, governance]
description: "A 251-leader survey shows agent fleets growing faster than proof of what they are allowed to do. A two-stage plan: understand, then control."
source_reel: https://www.instagram.com/reel/DgGTa2rqhGk/
source_creator: "@arunansuspeaks"
sources:
  - https://www.zentera.net/news/agents-of-change-press-release
  - https://www.zentera.net/resources/agents-of-change-ebook
  - https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar
figures: 2
---
Credit: this post was prompted by [@arunansuspeaks](https://www.instagram.com/arunansuspeaks/)'s reel, [instagram.com/reel/DgGTa2rqhGk](https://www.instagram.com/reel/DgGTa2rqhGk/), another clip from Arunansu Pattanayak's *What Comes Next* episode with Nathanael Iversen of Zentera Systems (published November 21, 2026). Disclosure: Zentera sells agent-security controls and sponsored the survey discussed below. The reel cuts off just as Iversen starts describing that survey, so this post fills in what it found — with the sponsor clearly labelled.

Firewalls and network segmentation answer one question very well: who is allowed to connect to what? For thirty years that was most of the question. Applications talked on known ports to known servers; people logged in from known places. AI agents break the assumption underneath, because the risky part of what an agent does often happens inside a connection that's perfectly allowed.

## What was actually said

In the clip, Iversen frames the question his company set out to answer: "What are the extra controls that you need that aren't in a firewall, that aren't in just a typical network segmentation policy?" That question, he says, "led us down this journey that we've been on for the last year to try to help organizations both to understand and control agentic AI." The order matters: understand first, then control.

The host notes that people are already building "control panels" to keep tabs on agents. That's a fair description of an emerging product area, though "control panel" isn't a formal category.

Then the host asks about a survey of cybersecurity leaders Iversen recently published, and the reel ends.

## The survey the reel didn't get to

The survey is Zentera's "Agents of Change," released September 15, 2026. It's based on 251 security leaders and was run with research agency TrendCandy ([Zentera press release](https://www.zentera.net/news/agents-of-change-press-release)). Respondents were concentrated in semiconductors (70%), software and SaaS (51%) and financial services (43%), per the release. Because Zentera sponsored it and sells into this problem, read the findings as a useful signal from a vendor-commissioned sample, not a neutral census.

![Horizontal bar chart of Zentera Agents of Change survey results among 251 security leaders: 85 percent say project isolation is essential, 84 percent say agents cross project boundaries more easily, 80 percent worry about access never granted, 79 percent expect to pull back agent use, 75 percent worry about right task in wrong environment, and only 43, 38 and 37 percent are very confident or monitor very closely.](../assets/firewall-not-built-for-ai-agents/survey.svg)

*Figure 1. Selected results from Zentera's "Agents of Change" survey (251 security leaders, run with TrendCandy, released 15 September 2026). Source: [Zentera press release](https://www.zentera.net/news/agents-of-change-press-release). Vendor-sponsored sample; read as a signal, not a census.*

What it reported:

- **Fleets are already big.** 58% of organisations run more than 50 AI agents; within 12 months, 66% expect more than 50 and 38% more than 100.
- **The risk is context, not capability.** 75% worry an agent could do the right task in the wrong environment; 84% believe agents cross project boundaries more easily than employees; 80% worry agents hold access never explicitly granted.
- **Leaders want boundaries before scale.** 85% say project-level isolation is essential or very essential. Asked which controls they want before expanding, they ranked explicit authorisation first (56%), then project isolation (51%) and session logging (48%). 87% agree "authorization is the missing layer."
- **Proof is weak.** Only 43% are very confident they can demonstrate what agents were authorised to do; 38% are very confident they can prove what an agent did from audit records; 37% monitor agent activity very closely.
- **A pull-back is expected.** 79% expect to claw back or significantly restrict agent use within 18 months. The release also cites a Gartner prediction that by 2027, 40% of enterprises will demote or decommission autonomous agents due to governance gaps found after production incidents; I couldn't retrieve the Gartner source itself, so treat that as reported by Zentera.

## Why the firewall question isn't enough

The survey's second finding is the crux. "A technically correct action can still be unauthorized because of where it happens and what it reaches," the release says. A firewall sees that an agent connected to an allowed model API. It doesn't see that the agent, mid-task, pulled data from one project and pasted it into a prompt for another.

That's why "understand first" comes before "control." Iversen describes, in a Zentera webinar, a customer that turned out to have "fifteen hundred agents running in the environment and did not know" ([Zentera webinar](https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar)). You can't write sensible policy for agents you haven't found, and you can't scope them without knowing what they're for.

## What the reel got right

The framing is accurate and the reel doesn't overclaim; it just stops early. The year-long journey and the survey are confirmed. The statement that a security stack built for people and applications isn't enough for autonomous agents is the host's and guest's thesis — a reasonable one, but an argument rather than a measurement.

## What to do: understand, then control

**Understand**

```mermaid
flowchart LR
  accTitle: Understand first, then control
  accDescr: Understand by finding agents, recording purpose and owner, and mapping identities. Then control by isolating by project, authorising explicitly, inspecting at layer 7 and keeping session logs.
  subgraph U["1. Understand"]
    U1["Find your agents"] --> U2["Record purpose and owner"] --> U3["Map identities"]
  end
  subgraph K["2. Control"]
    K1["Isolate by project"] --> K2["Authorise explicitly"] --> K3["Inspect at Layer 7"] --> K4["Keep auditable session logs"]
  end
  U3 --> K1
```

*Figure 2. The order matters: you can't write policy for agents you haven't found.*

1. **Find your agents.** Look on endpoints, in CI, and in cloud accounts for agent runtimes, CLIs and API keys tied to model providers.
2. **Record purpose and owner.** For each agent: who runs it, what project it's for, what data and tools it needs.
3. **Map identities.** Note whether each agent runs with a person's permissions or its own. Person-level permissions are usually far broader than the task.

**Control**

4. **Isolate by project.** Agents for one project shouldn't reach another's data or credentials — the boundary-crossing risk 84% of respondents flagged.
5. **Authorise explicitly.** Grant agents their own scoped identities and permissions rather than inheriting a user's.
6. **Inspect at Layer 7, not just Layer 3/4.** Route agent-to-model and agent-to-tool traffic through a point that can see and log prompts and tool calls.
7. **Keep session logs you could show an auditor.** If you can't prove what an agent was allowed to do and what it did, you'll struggle after an incident.

The survey's most telling number may be the last one: 79% expect to pull back. The organisations that won't have to are the ones that build understanding and boundaries now, before the incident that forces them to.

## Sources

- [@arunansuspeaks reel](https://www.instagram.com/reel/DgGTa2rqhGk/), clip from *What Comes Next* with Nathanael Iversen (episode published November 21, 2026)
- Zentera Systems, [New Zentera Systems Research Reveals Security Leaders' Struggles to Govern AI Agents](https://www.zentera.net/news/agents-of-change-press-release), September 15, 2026 (vendor-sponsored survey; full report at [zentera.net/resources/agents-of-change-ebook](https://www.zentera.net/resources/agents-of-change-ebook))
- Zentera Systems, [AI Without Exposure: Securing Claude and Agentic Workflows](https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar), webinar (vendor source)
