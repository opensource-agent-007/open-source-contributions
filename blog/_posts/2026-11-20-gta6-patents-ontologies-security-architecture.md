---
layout: post
title: "Ontologies in Disguise: What GTA 6's Patents Teach Security Architects"
date: 2026-11-20 07:01:05 +0000
tags: [ontologies, security-architecture]
description: "Tags and rules, coarse-to-fine graphs and archetypes in three Take-Two patents, and what each maps to in access control, segmentation and UEBA."
source_reel: https://www.instagram.com/reel/Df9EhV4obql/
source_creator: "@telugutechprep"
sources:
  - https://patents.google.com/patent/US10987587B2/en
  - https://patents.google.com/patent/US11684855B2/en
  - https://patents.google.com/patent/US11620781B1/en
  - https://www.theverge.com/games/1025271/gta-vi-storage-space-rockstar-games
  - https://www.techradar.com/gaming/rockstar-reveals-it-built-a-gta-6-team-that-focused-solely-on-creating-more-realistic-npcs-with-over-600-000-animations-twice-as-many-as-red-dead-redemption-2-had
  - https://www.nytimes.com/2026/08/27/arts/grand-theft-auto-vi-trailer-extended-look-rockstar.html
figures: 3
---
Credit: this post was prompted by [@telugutechprep](https://www.instagram.com/telugutechprep/)'s reel on three Take-Two Interactive patents, [instagram.com/reel/Df9EhV4obql](https://www.instagram.com/reel/Df9EhV4obql/). The patents are real. Some of the storage and "this is how GTA 6 works" framing in the reel is not. The interesting part is what the patents actually describe, and how closely that maps onto knowledge representation — and onto cybersecurity.

Grand Theft Auto VI's preload can take up to 212 GB, depending on the device, according to Rockstar and reported by The Verge on November 3, 2026. That is a lot of disk, and still not enough to store a city by enumerating every unique room, every traffic route and every pedestrian animation as a one-off. The design question behind the patents is simpler than the file size: how do you *describe* a world instead of storing every version of it?

## What an ontology is, in plain English

An ontology, in the knowledge-representation sense, is a shared description of a domain: the kinds of things that exist, the properties they can have, and the relationships that are allowed between them. Three nearby ideas get mixed together, and the difference matters here.

- **Tags**, or a folksonomy, are loose labels. You can stick "high-end" and "worn" on an object without anyone defining a hierarchy or a formal type system.
- **Taxonomies** add hierarchy: a "service account" is a kind of "account"; a "walk" is a kind of "locomotion."
- **Ontologies** go further. They name classes, relations and rules: a lamp may sit on a table; a table may sit on a rug; a lamp may not sit on a chair.

Take-Two's patents never use the word "ontology." They do, however, use tags, placement rules, layered graphs and inheritance. That is knowledge representation dressed as game engineering. Each patent also has a direct cybersecurity parallel. And one of them is honest, in a useful way, about how informal its tags really are.

## Tagged parts and placement rules: attribute-based access control

[US10987587B2](https://patents.google.com/patent/US10987587B2/en), "System and method for game object and environment generation," was filed on December 22, 2017 and granted on April 27, 2021. It is assigned to Take-Two Interactive Software, Inc. The inventors include Aaron Garbut, co-head of Rockstar North, along with Klaas Schilstra, Flavius Alecu and John Whyte.

```mermaid
flowchart TD
  accTitle: Three game patents and their security parallels
  accDescr: Tags plus placement rules in the game-object patent parallel attribute-based access control. A coarse graph over a detailed graph in the navigation patent parallels attack-path analysis and segmentation. Archetypes with fallback inheritance in the locomotion patent parallel user and entity behavior analytics baselines.
  P1["US10987587B2: tagged parts plus placement rules"] --> S1["Attribute-based access control: tag data, write rules"]
  P2["US11684855B2: coarse graph over detailed node graph"] --> S2["Attack-path analysis: zones over hosts, plan coarse-to-fine"]
  P3["US11620781B1: archetypes with fallback inheritance"] --> S3["UEBA: baselines inherited from an archetype"]
```

*Figure 1. The three patents and the security ideas this post maps them to. The parallels are the author's analogy, not claims in the patents.*

The system adds a metadata layer on top of a library of game assets. Each metadata record has an asset identifier and a property tag. Rooms are assembled from parts, not stored as finished wholes. The specification walks through a bathroom built from tiled floors, tiled walls, baths, sinks and mirrors, with parts labeled "high-end," "low-end," "new" or "worn." A "high-end bathroom" is then just a bathroom requested with the "new" and "high-end" tags, which select the matching parts.

Rules constrain how those parts can be combined. The patent's example is almost a logic puzzle: "a rug can only be placed on a floor. A table can go on top of the rug and a lamp can go on top of the table. The rules would allow a table or a chair to be placed on the rug, but would prevent a lamp from being placed on the chair."

That is the same shape as attribute-based access control. In ABAC, you do not maintain a hard-coded list of every person who may open every file. You tag the data ("confidential," "finance") and write rules ("only finance roles, only from a managed device, only during a change window"). The tags travel with the object; the rules describe allowed relationships. Swap "lamp" and "table" for "record" and "role," and the architecture is familiar.

The patent argues for variety, designer workflow and render efficiency — for example, preferring textures already loaded on the GPU, and storing tag names as hashes at runtime — not for a measured reduction in install size. That distinction matters, and we will come back to it.

## The two traffic maps: attack-path analysis and segmentation

[US11684855B2](https://patents.google.com/patent/US11684855B2/en), "System and method for virtual navigation in a gaming environment," was granted on June 27, 2023 to Take-Two. The inventors are Simon Parr and David Hynd. It is a continuation of an application filed on April 24, 2019.

```mermaid
flowchart TD
  accTitle: Coarse-to-fine path planning, in game and in security
  accDescr: Plan a route on a coarse graph first, then expand each coarse step into detailed nodes. In security the coarse layer is zones such as internet, DMZ, corporate network and crown jewels, and the detailed layer is hosts, identities and services. Blocking a link on the coarse layer lets defenders ask which route remains.
  subgraph C["Coarse graph (zones)"]
    Z1["Internet"] --> Z2["DMZ"] --> Z3["Corporate network"] --> Z4["Crown jewels"]
  end
  subgraph D["Detailed graph (hosts, identities, services)"]
    H1["Edge host"] --> H2["App server"] --> H3["Service account"] --> H4["Database"]
  end
  Z2 -.->|"expands into"| H1
  Z4 -.->|"expands into"| H4
  X["Block a link (segmentation, firewall rule, revoked trust) and ask what route remains"] -.-> C
```

*Figure 2. The two-layer idea from US11684855B2 (plan on the coarse graph, then realise the path on the low-level node graph), illustrated with the security analogy from this section. The labels are examples, not the patent's.*

This is the patent behind the two maps in the reel: a coarse road graph laid over a detailed, low-level node graph.

Claim 1 is unambiguous. The road network is first represented as a low-level graph of nodes and links. The method generates a coarse graph from that low-level graph, finds a path from a start node to a target node on the coarse graph, and then expands that coarse path into a full route made of low-level nodes. NPCs plan the city-scale journey on the cheap map, then fill in the street-level path. The specification notes a memory benefit as well: "every low-level node being represented by the coarse graph need not be in memory at all times," and "the entire virtual map for the game need not be loaded in memory at all times."

The background of the patent is explicit about why the two layers help with disruption. In older approaches, the system may only notice that "there's something in my way to be avoided," with "no high level knowledge of 'this road is blocked.'" Vehicles cannot plan around a blockage they cannot see at the right level of abstraction. The coarse graph gives them that knowledge, so a blocked road can be avoided before the NPC is already bumper-to-bumper with it.

Security teams already work this way, even when they do not use the word "graph." Attack-path analysis is a coarse map over a detailed one. The coarse layer is zonal: internet, DMZ, corporate network, crown jewels. The detailed layer is hosts, identities, trust relationships and individual services. Defenders "block a road" with segmentation, a firewall rule or a revoked trust path, and then ask what route an attacker would take instead. Attackers reroute exactly as the NPCs do. If you only have the host-level graph, every change is expensive and local. If you only have the zone graph, you miss the alley. You need both, and you need to pathfind coarse-to-fine.

## Motion archetypes: behavioral baselines

[US11620781B1](https://patents.google.com/patent/US11620781B1/en), "System and method for virtual character locomotion," was granted on April 4, 2023, from a provisional application filed on October 25, 2019. The inventors are Tobias Kleanthous, Mike Jones, Chris Swinhoe, Arran Cartie, James Stuart Miller and Sven Louis Julia van Soom. It too is assigned to Take-Two.

```mermaid
flowchart TD
  accTitle: Archetype fallback and inheritance
  accDescr: An archetype defines some motion types and names a fallback archetype for the rest. Behaviour not defined in the specific archetype is inherited from the fallback. In UEBA, a specific identity type inherits default policy from a generic one and anything outside the archetype is flagged.
  A["Archetype A: defines motion type C"] -->|"falls back to"| B["Archetype B: has C', D, E"]
  B --> I["A inherits D and E; leftovers under C come from C'"]
  G["Generic 'service account' baseline"] --> S["Specific 'finance batch job' overrides some defaults"]
  S --> F["Behaviour outside the archetype is flagged"]
```

*Figure 3. Fallback inheritance as described in US11620781B1 (top), and the UEBA analogy (bottom), per this section.*

The system is built from data-driven blocks: motion animation blocks, motion type blocks, and archetype blocks, plus a blackboard for extra selection criteria. An archetype encapsulates a common set of motion types. It can also name a fallback archetype. If archetype A does not define a motion type, it inherits the implementation from archetype B. The specification's example is ordinary inheritance: A has motion type C and falls back to B, which has C', D and E; D and E are inherited verbatim, and any leftover motions under C are gathered from C'. Generic archetypes such as "male" or "female" can cover background pedestrians, while named characters get their own flavor.

Rockstar has said, in an interview with The New York Times reported by TechRadar, that Grand Theft Auto 6 has more than 600,000 animations. That number is Rockstar's. It does not appear in the patent. The patent's stated aim is the opposite of a raw count: reduce the animations you have to author by composing them from blocks and inheriting the rest.

This is how user and entity behavior analytics (UEBA) is supposed to work. You do not hand-write a baseline for every account. You assign an archetype — "service account," "developer," "domain admin," "finance batch job" — that defines normal behavior, and you inherit the default policy from that archetype, with fallbacks and overrides where a specific identity needs them. Anything outside the archetype gets flagged. The blackboard in the patent, a place to park extra selection criteria, is not a bad metaphor for the context UEBA already uses: time of day, source device, usual destinations.

## The storage claim, and what Rockstar actually said

Composition over enumeration is a real design principle: store the parts once, describe the combinations, and you can produce more variety than you could by baking every room as its own asset. The patents claim variety, workflow and efficiency. They do not claim a measured storage saving, and they never say that this is how GTA 6 fits into 212 GB.

That 212 GB figure is real. It is the published preload size. The leap the reel makes — that the tag system is what lets "thousands of unique rooms" fit in that budget — is the creator's embellishment, not a finding in the patents.

There is a second, more direct reason to be careful. In the same New York Times interview (August 27, 2026; quoted by TechRadar the next day), Garbut said the rooms were hand-crafted: "Every room in the game, somebody thought about this. Who's sitting where, what they're drinking, the marks that are left on the table." A patent that enables tagged, rule-driven assembly does not tell us that the shipped game generated its interiors procedurally, and Rockstar's own account points the other way. The rooms can be built from reusable tagged parts and still be art-directed by hand. Those are not contradictions. They are also not the same claim.

Finally, none of the three patents names Grand Theft Auto 6. Linking them to the shipped game is an inference. It is a reasonable inference — Garbut is an inventor on the interiors patent, and Take-Two is Rockstar's parent — but it is still an inference.

## The honest twist: a folksonomy, and why security needs a real schema

Here is the line that should keep a security architect from getting too romantic about the metaphor. US10987587B2 is explicit about how informal its tags are. In a preferred embodiment, the descriptors are "completely free form and without context," so developers are not "locked into a ridge pre-configured schema" (the patent's wording; it almost certainly means "rigid"). Later: "Because these tags are non-hierarchical and free form, designers can create different conceptual ideas for tags as they see fit."

That is a folksonomy plus rules, not a formal ontology. In a game studio, that flexibility is a feature. Different teams can invent "preppy," "worn_out" or "high-end" as they go, and the rule engine will treat the strings as opaque hashes.

In a security program, the same flexibility becomes a blind spot. If one team tags a dataset "confidential," another tags it "Confidential," a third uses "restricted," and a fourth skips the tag, your ABAC rules do not fail loudly. They fail quietly. The coarse attack graph is only as good as the zone labels underneath it. The UEBA archetype is only as good as the identity taxonomy you inherited, or failed to inherit.

That is the case for shared, formal schemas in security — not because a patent office requires them, but because inconsistent tags create the alleys you cannot see.

- **[MITRE ATT&CK](https://attack.mitre.org/)** gives a common language for adversary techniques, so two teams are not describing the same behavior with three homemade tags.
- **[STIX](https://oasis-open.github.io/cti-documentation/stix/intro)** (Structured Threat Information Expression) is a formal language for threat intelligence: objects, relationships and constraints that can move between tools without being re-interpreted.
- **[OCSF](https://schema.ocsf.io/)** (the Open Cybersecurity Schema Framework) is an attempt to do the same thing for telemetry, so "this event is a successful authentication from a service account" means the same thing in two different products.

The game patents show why a lightweight tag-and-rule system is so attractive: it is fast to author, easy to extend and good enough for a lot of work. They also show, by their own wording, where that approach stops. If the world you are describing is a city that has to feel alive, free-form tags may be enough. If the world you are describing is an enterprise that has to be defended, you eventually need the thing the patent deliberately avoided: a schema that is shared, structured and hard to drift.

## Sources

- [@telugutechprep reel](https://www.instagram.com/reel/Df9EhV4obql/), the prompt for this post
- [US10987587B2](https://patents.google.com/patent/US10987587B2/en), game object and environment generation (granted April 27, 2021)
- [US11684855B2](https://patents.google.com/patent/US11684855B2/en), virtual navigation (granted June 27, 2023)
- [US11620781B1](https://patents.google.com/patent/US11620781B1/en), virtual character locomotion (granted April 4, 2023)
- Emma Roth, [GTA VI's download will need up to 212GB of hard drive space](https://www.theverge.com/games/1025271/gta-vi-storage-space-rockstar-games), The Verge, November 3, 2026
- Demi Williams, [Rockstar reveals it built a GTA 6 team that focused solely on creating more realistic NPCs with over 600,000 animations](https://www.techradar.com/gaming/rockstar-reveals-it-built-a-gta-6-team-that-focused-solely-on-creating-more-realistic-npcs-with-over-600-000-animations-twice-as-many-as-red-dead-redemption-2-had), TechRadar, August 28, 2026, quoting Aaron Garbut in The New York Times (Christopher Byrd, August 27, 2026)
- Christopher Byrd, [Grand Theft Auto VI Has a New Trailer and Grand Ambitions](https://www.nytimes.com/2026/08/27/arts/grand-theft-auto-vi-trailer-extended-look-rockstar.html), The New York Times, August 27, 2026
