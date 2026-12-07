---
layout: post
title: "Everyone Is a Hero Until Production Breaks: The Accountability Gap in Free AI Clones"
date: 2026-10-17 16:09:01 +0000
tags: [open-source, risk-management]
description: "AI-built clones of paid tools are impressive, but support, security response and data handling are not code. What the projects' own terms say."
source_reel: https://www.instagram.com/reel/DemgMsqMydS/
source_creator: "@buildwithsxhib"
sources:
  - https://arstechnica.com/ai/2026/10/software-is-over-bold-ai-developer-takes-aim-at-adobe-with-open-source-clones/
  - https://www.infoq.com/news/2026/10/photocraft-adobe-parity/
  - https://github.com/storytold/figcraft
  - https://github.com/storytold/figcraft/blob/main/docs/online-sharing-terms.md
figures: 2
---
Credit: this post was prompted by [@buildwithsxhib](https://www.instagram.com/buildwithsxhib/) (Sahib Singh)'s reel, [instagram.com/reel/DemgMsqMydS](https://www.instagram.com/reel/DemgMsqMydS/), posted October 17, 2026 with the caption "Reverse Engineer Anything and Everything." It's an opinion piece about the October wave of AI-built, open-source look-alikes of Adobe, Word and Figma. Its central point — free software doesn't come with someone accountable when it breaks — is fair. But it mixes in a hypothetical disaster, a stereotype, and a "reverse engineered" label the projects themselves reject.

## What the reel said

"Everyone is a hero until production breaks." The internet cheered that "a vibe coder copied Adobe, he reverse engineered Microsoft Word, he copied Figma, made it open source." Then: "Tuesday arrives: the free GitHub repo deletes 10,000 important photos of your client." With Adobe, you had a support contract and could sue. Now you "have to go to Telegram or Discord, find the 19-year-old," and hope he doesn't send you a malicious link. Meanwhile "your legal team and your tech team are having panic attacks because they do not know where the data went."

## What actually happened

In early October 2026, developer Brandon Thomas announced a set of open-source apps recreating the interfaces and tools of seven Adobe products. He said he "used Anthropic's Claude Opus 5.5 to create 'clean-room replacements'" in Rust, with browser versions ([Ars Technica, Oct 7](https://arstechnica.com/ai/2026/10/software-is-over-bold-ai-developer-takes-aim-at-adobe-with-open-source-clones/)). He was not modest about it: "Software is over," he wrote, claiming to have "one-shotted Photoshop." The project, under the ArtCraft name and the storytold GitHub organisation, also includes WordCraft and FigCraft.

The same month, he was much more careful on Hacker News: "I wasn't ready to post this to HN," and the project is "not anywhere close to ready" ([InfoQ](https://www.infoq.com/news/2026/10/photocraft-adobe-parity/)). InfoQ notes that earlier Reddit posts had projected "roughly 100% parity within a month," and that "the repository sides with the Hacker News version."

## What the reel got right

**The hype was real.** These projects went viral, and "free Adobe" was a common reaction.

```mermaid
flowchart TD
  accTitle: The accountability gap between a commercial licence and a free project
  accDescr: A commercial licence comes with support, service commitments and a party you can hold responsible. A free project usually has none of these and says so, as the FigCraft sharing terms show: no backups you can rely on, no uptime promise, unencrypted storage, deletion after 30 days unopened.
  subgraph P["Commercial licence"]
    P1["Support contract"] --- P2["Service commitments"] --- P3["Someone accountable"]
  end
  subgraph F["Free AI-built clone (e.g. FigCraft's default sharing server)"]
    F1["'Free and experimental'; no uptime promise"] --- F2["No backups you can rely on"] --- F3["Unencrypted storage; deleted after 30 days unopened"]
  end
```

*Figure 1. The reel's genuine insight. Right-hand column quotes FigCraft's [online-sharing terms](https://github.com/storytold/figcraft/blob/main/docs/online-sharing-terms.md) (last updated 13 October 2026).*

**The accountability gap is real.** This is the reel's genuine insight. A commercial licence comes with support, service commitments and someone you can hold responsible. A free GitHub project usually comes with none of those, and usually says so.

FigCraft's own terms for its default online-sharing server make the point better than any hypothetical ([FigCraft online-sharing terms](https://github.com/storytold/figcraft/blob/main/docs/online-sharing-terms.md), last updated October 13, 2026):

- "The service is free and experimental… files on it can be lost or removed. There are no backups you can rely on and no uptime promise."
- "Keep your own saved copy of everything you share."
- The server "stores files unencrypted, so the operators can technically read them," and users are told not to share confidential or sensitive material through it.
- Shared files are deleted after nobody opens them for 30 days.

That's honest documentation. It's also exactly why you shouldn't put client work there.

## What the reel got wrong

**"Reverse engineered."** The projects say the opposite. FigCraft's README describes it as "clean-room: implemented from public documentation and observed behaviour only. No proprietary code, file formats, icons or images" ([FigCraft on GitHub](https://github.com/storytold/figcraft)). Whether that holds up is a fair question, but "reverse engineered Word" is internet shorthand, not what the authors claim. The caption's "Reverse Engineer Anything" also echoes REA, a separate reverse-engineering tool; I found no source tying ArtCraft to it, and I'm not describing how it works.

**"A completely free version of this billion-dollar company."** Free and open source (MIT or Apache-2.0), yes. Complete, no. FigCraft carries an "early alpha" status badge, and its README says `.fig` files open only on a "best effort" basis. Its self-hosted server is labelled "preview."

**"Vibe coder."** Thomas used AI heavily, but treating him as a hobbyist who stumbled into this is the reel's characterisation, not a documented fact.

**The Tuesday disaster.** "The free GitHub repo deletes 10,000 important photos of your client" is a cautionary scenario. I found no record of it happening. The real risk is narrower and documented: FigCraft's default server warns you files can be lost.

**The 19-year-old on Discord.** A stereotype. The ArtCraft project has a Discord community, but FigCraft's terms list an email contact for the server. The general warning — be careful clicking links from strangers offering support — is sound advice anywhere, but this isn't a documented account of these projects.

**"The only people thrilled… were already using free copies from torrents."** Opinion, with no evidence offered. I'm not repeating the unofficial download site the reel names.

## What it means

The interesting question isn't whether AI can rebuild an interface. It's what happens to the parts of software that aren't code: support, security response, data handling, legal responsibility. A clean-room clone can copy the tools. It can't copy a vendor's obligations.

The reel's closing question — if AI can do all this, why not launch it as a business? — is fair. Running software for paying customers means taking on exactly the accountability the reel says is missing.

## Defensive takeaway

If your team is tempted by a free, AI-built alternative to a paid tool:

```mermaid
flowchart TD
  accTitle: Deciding whether to adopt a free AI-built alternative
  accDescr: Read the project's status and terms. If it is early alpha or has no backup promise, keep client data off it. Download only from official sources, decide who supports it, back up independently, and pilot on non-critical work first.
  S["Free AI-built alternative to a paid tool"] --> R["Read its status and terms; download only from the official repo"]
  R --> D{"Will it hold client or confidential data?"}
  D -->|"yes"| E{"Do you run and back up the server yourself, with a named supporter?"}
  E -->|"no"| N["Don't. Keep client data off preview services"]
  E -->|"yes"| P["Pilot on non-critical work first"]
  D -->|"no"| P
  P --> B["Keep an independent backup; never let one tool hold the only copy"]
```

*Figure 2. The seven-point checklist as a decision tree.*

1. **Read the project's own status and terms.** "Early alpha" and "no backups you can rely on" mean what they say.
2. **Keep client and confidential data off preview services.** Use local files, or a server you run and back up.
3. **Back up independently.** Never let a single tool — free or paid — hold the only copy.
4. **Know where data goes.** Before adopting any tool, find out whether it stores files on someone else's server, and whether that storage is encrypted.
5. **Decide who supports it.** If the answer is "a community Discord," that may be fine for experiments, but not for production client work.
6. **Download only from official sources.** Get releases from the project's own repository, not from mirrors or unofficial download sites.
7. **Pilot before you switch.** Try it on non-critical work and see what breaks.

Free software can be excellent. But "free" describes the price, not the accountability.

## Sources

- [@buildwithsxhib reel](https://www.instagram.com/reel/DemgMsqMydS/), posted October 17, 2026
- Ars Technica, ["Software is over": Bold AI developer takes aim at Adobe with open source clones](https://arstechnica.com/ai/2026/10/software-is-over-bold-ai-developer-takes-aim-at-adobe-with-open-source-clones/), Kyle Orland, October 7, 2026
- InfoQ, [Developer behind the AI-Built Adobe Clones Says They Are "Not Anywhere Close to Ready"](https://www.infoq.com/news/2026/10/photocraft-adobe-parity/)
- [storytold/figcraft on GitHub](https://github.com/storytold/figcraft) (README, checked November 29, 2026)
- FigCraft, [Online sharing through the default server: terms and privacy](https://github.com/storytold/figcraft/blob/main/docs/online-sharing-terms.md), last updated October 13, 2026
