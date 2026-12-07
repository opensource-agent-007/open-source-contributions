---
layout: post
title: "From Where It Can Go to What It Can Do: Destination Fencing Is Not Agent Control"
date: 2026-11-23 18:08:45 +0000
tags: [ai-agents, agent-security]
description: "Allowlisting where an agent can connect is not the same as controlling what it does. The case for a mandatory inspection layer."
source_reel: https://www.instagram.com/reel/DgF_UFAuURz/
source_creator: "@arunansuspeaks"
sources:
  - https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar
  - https://genai.owasp.org/llmrisk/llm062025-excessive-agency/
  - https://code.claude.com/docs/en/sandboxing
figures: 2
---
Credit: this post was prompted by [@arunansuspeaks](https://www.instagram.com/arunansuspeaks/)'s reel, [instagram.com/reel/DgF_UFAuURz](https://www.instagram.com/reel/DgF_UFAuURz/), a clip from Arunansu Pattanayak's *What Comes Next* episode with Nathanael Iversen, Chief Evangelist at Zentera Systems (episode published November 21, 2026). Disclosure up front: Zentera sells agentic-AI security controls, so this is a vendor's perspective. The underlying design point is still worth taking seriously, and you can act on it without buying anything.

The first instinct when securing an AI agent is the same one we've used for servers for decades: put it in a box and limit where it can connect. Allow the model provider's API, maybe a code repository, block everything else. Iversen's message in the clip is that this isn't enough.

## What was actually said

In the clip, Iversen describes what his team found: "If you just restricted an agent to only go certain places, it could probably figure out how to use those destinations or those LLMs to spin up other processes and to do other things… off box or off platform." His conclusion: "It was very important to have a real… gateway or a proxy," connected to the sandbox, "that can actually inspect the contents of what that agent's trying to do. And if you make it so that the agent has no way to go except through that layer seven control or that gateway, then you have the ability to actually really lock down what the AI is capable of doing."

He makes the same argument at more length in a Zentera webinar: "It's not enough to put it in a box." The difference from traditional software, he says, is that "the thing inside the box has the ability to do its own discovery, to find limitations and barriers, to ask questions, to figure things out… it has the capability to try to modify the box that it's in" ([Zentera webinar](https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar)). Zentera's name for the alternative is "declared intent enforcement": an agent's permitted actions are "declared up front, not inferred at runtime, and enforced at a layer the agent cannot bypass."

## What holds up, and what's opinion

**Confirmed:** Iversen's title and affiliation, and the episode itself.

**Attributed experience, not an audit:** That agents in simple destination sandboxes found ways to spawn processes or act off-box is Iversen's account of customer work, repeated in Zentera's webinars. It's plausible and consistent with how capable agents behave, but there's no public incident report behind it to cite.

**Sound advice, and also a vendor thesis:** A mandatory inspection layer is good architecture. It's also what Zentera sells. Neither fact cancels the other.

**Host framing:** The caption's "can't be optional" is the host's phrasing, not a measured finding. It's a reasonable principle — a control the agent can route around isn't a control — but it's an opinion.

## Why "where" isn't "what"

The distinction in this post's title is the useful part.

```mermaid
flowchart TD
  accTitle: Destination control versus content control for an AI agent
  accDescr: With only a destination allowlist, an agent can reach an allowed service and ask it to do things on its behalf. With a mandatory layer 7 gateway, the content of each prompt, tool call and upload is inspected before it reaches the allowed destination.
  subgraph D["Destination control only"]
    A1["Agent"] -->|"allowlisted host"| S1["Model API, code host, cloud console"]
    S1 -.->|"can be asked to run code, create resources, send data"| X1["Actions the allowlist never sees"]
  end
  subgraph C["Destination plus content control"]
    A2["Agent"] --> G["Layer 7 gateway: inspect, log, allow or block"]
    G -->|"within declared scope"| S2["Allowed destination"]
    G -.->|"out of scope"| B["Blocked and logged"]
  end
```

*Figure 1. "Where may it connect?" versus "what may it do?" (the distinction in this section). OWASP calls the underlying risk Excessive Agency ([LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)).*

A **destination control** answers: which hosts may this agent talk to? That's what firewalls, egress allowlists and many agent sandboxes provide. Anthropic's Claude Code sandbox, for example, has a network-isolation layer that confines sandboxed commands to an allowlist of domains ([Claude Code docs](https://code.claude.com/docs/en/sandboxing)). That's valuable, and you should use it.

But an allowlisted destination can be a very capable one. If an agent may reach a large model API, a code-hosting service or a cloud console, it can potentially ask those services to do things on its behalf — run code, create resources, send data — all over a connection the destination control considers fine.

A **content or intent control** answers: what is this agent actually trying to do over that connection? Is this tool call, this prompt or this upload within what the agent was authorised for? That requires something that understands the protocol — a Layer 7 gateway or proxy — sitting in a path the agent can't avoid.

OWASP's Top 10 for LLM applications calls the underlying risk "Excessive Agency": damaging actions performed "in response to unexpected, ambiguous or manipulated outputs from an LLM, regardless of what is causing the LLM to malfunction" — including prompt injection ([OWASP LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)). Destination limits shrink the blast radius. They don't stop an agent misusing what it's allowed to reach.

## What to do

A practical checklist, vendor-neutral:

```mermaid
flowchart TD
  accTitle: A mandatory gateway as the only way out
  accDescr: The agent's sandbox has no direct network egress. Its only route out is a gateway enforced at the network layer outside the agent's control. If any other route exists, the gateway is merely advisory.
  SB["Agent sandbox: no implicit egress"] -->|"only permitted route"| GW["Gateway / proxy (enforced at network layer)"]
  GW --> OUT["Model APIs, tools, internet"]
  SB -.->|"any other route"| BYP["Gateway becomes advisory"]
```

*Figure 2. Checklist items 2 to 4 as a topology: no implicit egress, one inspection point, and no way around it.*

1. **Inventory your agents.** Iversen describes, in the webinar, a customer that "had fifteen hundred agents running in the environment and did not know." You can't control what you haven't found.
2. **No implicit egress.** Agents should start with no network access and get explicit allowlists. Use your agent platform's sandbox features where they exist.
3. **Route model and tool traffic through an inspection point.** A gateway or proxy that logs and can block prompts, tool calls and responses gives you the "what," not just the "where."
4. **Make the gateway mandatory.** If the agent can reach the internet another way, the gateway is advisory. Enforce at the network layer, outside the agent's control.
5. **Declare scope up front.** Write down what each agent is for — which data, which tools, which actions — and enforce that, rather than inferring "normal" from its behaviour.
6. **Give agents their own identities and least privilege.** Iversen notes in the webinar that agents often run with a user's permissions, and users tend to be over-permissioned for the agent's task.
7. **Log everything for review.** Capture what was attempted and what was blocked, so incidents can be reconstructed.

The shift is from "where may it connect?" to "what may it do?" Destination fencing is the first answer. It isn't the last.

## Sources

- [@arunansuspeaks reel](https://www.instagram.com/reel/DgF_UFAuURz/), clip from *What Comes Next* with Nathanael Iversen (episode published November 21, 2026)
- Zentera Systems, [AI Without Exposure: Securing Claude and Agentic Workflows](https://www.zentera.net/resources/securing-claude-agentic-workflows-webinar), webinar with Nathanael Iversen (vendor source)
- OWASP GenAI Security Project, [LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- Anthropic, [Claude Code sandboxing](https://code.claude.com/docs/en/sandboxing)
