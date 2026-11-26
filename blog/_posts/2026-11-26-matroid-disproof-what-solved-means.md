---
layout: post
title: "Two 53-Digit Numbers on X: What a Matroid Disproof Shows, and What 'Solved' Must Mean"
date: 2026-11-26 13:01:02 +0000
tags: [mathematics, formal-verification, ai-research, fact-check]
description: "A conjecture on dual Chow polynomials was refuted with two negative discriminants. What is verified, what is pending review, and what the reel got wrong."
source_reel: https://www.instagram.com/reel/DgNKe4Bu7-q/
source_creator: "@aden_gomes"
sources:
  - https://arxiv.org/abs/2605.28474
  - https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/
  - https://itsdavis.com/solved-conjectures/
  - https://github.com/1337isnot1337/solved-conjectures
  - https://github.com/1337isnot1337/solved-conjectures/issues/111
figures: 2
---
Credit: this post was prompted by [@aden_gomes](https://www.instagram.com/aden_gomes/) (Aden Gomes)'s reel, [instagram.com/reel/DgNKe4Bu7-q](https://www.instagram.com/reel/DgNKe4Bu7-q/), posted November 26, 2026 as "Day 7 of Alien Mathematics." It's an engaging story with an unusually honest second half: "A page saying solved is not the same as solved." Most of it checks out. Two details need correcting, and one number has already changed.

## What the reel said

"On Tuesday, someone posted two numbers on X. Both negative, 53 digits each, and one line under them: a maths conjecture is false." In May, three mathematicians had conjectured that a formula built from any matroid "always has real answers." Someone built an enormous matroid, ran the formula, and found two quadratic discriminants — the b² − 4ac from school — both negative. "No real answers. The guess is dead."

The work, the reel says, started November 20 and was done by the 23rd, by "one person, and an AI." The same page lists 159 results "posted in about a week." Then the caveats: the conjecture was only six months old; "no referee has checked it"; "a computer did check this one, and most of the other results haven't been computer checked at all."

## What the conjecture was

In a paper submitted to arXiv on May 27, 2026, *Dual Chow polynomials of matroids and posets*, Giovanni Caiolo, Luis Ferroni and Elena Hoster introduced "dual Chow" polynomials ([arXiv:2605.28474](https://arxiv.org/abs/2605.28474)). Matroids are abstract structures that capture the idea of independence — which elements of a set depend on which — and turn up in graphs, linear algebra and optimisation. The reel's "the maths of what depends on what" is a fair shorthand.

According to the proof page, the authors conjectured (Conjecture 7.3) that these polynomials are always real-rooted. They conjectured the same for a related "dual right augmented" polynomial. "Always has real answers" is a reasonable popularisation.

## What the counterexample shows

The proof page sits on a site called Solved conjectures. Its theorem: "For every prime power q ≥ 17 there is a simple rank-five matroid M_q such that its dual Chow polynomial has no real roots, and its dual right augmented Chow polynomial has exactly one real root, at −1. In particular this refutes the unrestricted real-rootedness assertion of Caiolo–Ferroni–Hoster, Conjecture 7.3" ([proof page](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/)).

The certificate really is school maths. The page gives two quadratics whose discriminants, g₁² − 4g₀g₂ and h₁² − 4h₀h₂, are:

- −11062769241414341239970603495681493737981374532130995
- −11061733404916469626152098526056073213151599377977031

Both are 53 digits and negative. These are the numbers shown in the reel.

The page's status line, dated November 23, 2026: "complete written disproof of Conjecture 7.3 and of the accompanying dual right augmented real-rootedness conjecture; exact independent calculations agree. The full family is verified in Lean. External review is pending… Priority is not asserted."

## What the reel got right

- **The two 53-digit negative discriminants.** They match the proof page exactly.
- **The May 2026 paper and its three authors.** Confirmed on arXiv.
- **The timeline.** The public issue for this conjecture in the project's GitHub repository was opened November 20, 2026 at 19:57 UTC ([issue #111](https://github.com/1337isnot1337/solved-conjectures/issues/111)). The page's written-disproof status is dated November 23.
- **"One person, and an AI."** The repository describes itself as a "math drop, curated by myself and 6.2-astra" ([GitHub](https://github.com/1337isnot1337/solved-conjectures)). The repository was created November 18 — about a week before the X post.
- **"Internally reviewed, not refereed."** The page says external review is pending and priority isn't asserted.
- **"A page saying solved is not the same as solved."** The right instinct.

## What needs correcting

**"No real answers" — for both polynomials.** True for the dual Chow polynomial. Not for the second one, which "has exactly one real root, at −1." Having one real root out of five still means it isn't real-rooted, so the conjecture is still refuted. But "no real answers" overstates it for the second polynomial.

![Stacked bar chart of the Solved conjectures catalogue: in the reel's snapshot of 159 entries, 58 were formalised in Lean, 50 partially and 51 not; on 29 November 2026 the site listed 236 entries, 93 formalised, 43 partial and 100 not.](../assets/matroid-disproof-what-solved-means/formalisation.svg)

*Figure 1. Formalisation status of the catalogue, in the reel's on-screen snapshot versus the site on 29 November 2026. Source: [Solved conjectures](https://itsdavis.com/solved-conjectures/). Counts are the site's own categories.*

**"Most of the other results haven't been computer checked at all."** The reel's own on-screen snapshot contradicts this. It reads 159 entries: 58 formalised in Lean, 50 partially formalised and 51 not formalised. So roughly two-thirds had at least some machine-checked component. When I checked the site on November 29, 2026, it listed "236 research entries · 93 stated results formalized in Lean · 43 partial formalizations · 100 not formalized" ([Solved conjectures](https://itsdavis.com/solved-conjectures/)). The catalogue is still growing fast. Treat the reel's 159 as a snapshot.

**"So big no computer could ever draw it."** The construction is an infinite family of matroids, one for each prime power q ≥ 17. These are verified by counting and exact computation, not by drawing. "Big" is fair. The point is that the check doesn't need a picture.

## What "solved" still has to mean

Two different things are verified here, and they shouldn't be blurred.

```mermaid
flowchart TD
  accTitle: Two things that must be verified before a conjecture counts as solved
  accDescr: Arithmetic: the discriminants are negative, confirmed by independent exact calculation and a Lean proof. Faithfulness: whether the formal statement and the construction match the conjecture as the authors meant it, which needs external review that the page says is pending.
  C["Claim: conjecture refuted"] --> A["Arithmetic: both discriminants negative (independent exact calculations agree; Lean verifies the family)"]
  C --> F["Faithfulness: does the construction and formal statement match the authors' conjecture?"]
  A --> OK["Done, per the page"]
  F --> P["External review pending; priority not asserted"]
```

*Figure 2. The two kinds of checking this section separates. Status wording is from the [proof page](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/).*

**Arithmetic.** If the numbers are right, a negative discriminant settles it. The page says independent exact calculations agree, and that Lean "constructs the simple rank-five matroid, counts its flat flags, and proves both dual polynomials fail to split over the reals."

**Faithfulness.** Does the formal statement match the conjecture as the authors meant it? Does the construction really produce the objects the conjecture is about? That's what external review is for, and the page says it's pending.

The original authors are the obvious first reviewers. A conjecture posed six months ago is a reasonable target. It isn't a centuries-old problem, as the reel itself says.

## What it means

The reel's "alien mathematics" framing is about speed and channel. A result that might once have taken a paper, a journal and a year appeared as two numbers in a social post, with a formal proof attached. If AI-assisted work like this scales — 236 entries in under two weeks — the bottleneck moves from finding results to checking them.

## Takeaway for readers

1. **Find the primary page.** The X post is a headline. The proof page has the theorem, the status and the caveats.
2. **Read the status line.** "Internally reviewed," "external review pending" and "priority not asserted" are doing real work.
3. **Separate the certificate from the construction.** A negative discriminant is simple. Building the right matroid is not.
4. **Check the numbers yourself when you can.** The reel's 159 was accurate when filmed; the live count is different now.
5. **Wait for the authors and referees** before calling it settled.

Two numbers on X can end a conjecture. They don't end the checking.

## Sources

- [@aden_gomes reel](https://www.instagram.com/reel/DgNKe4Bu7-q/), posted November 26, 2026
- Giovanni Caiolo, Luis Ferroni, Elena Hoster, [Dual Chow polynomials of matroids and posets](https://arxiv.org/abs/2605.28474), arXiv, submitted May 27, 2026
- Solved conjectures, [Counterexample to the Caiolo–Ferroni–Hoster conjecture: Proof](https://itsdavis.com/solved-conjectures/results/caiolo-ferroni-hoster/proof/) (status dated November 23, 2026)
- Solved conjectures, [catalogue home page](https://itsdavis.com/solved-conjectures/) (checked November 29, 2026)
- GitHub, [1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) and [issue #111](https://github.com/1337isnot1337/solved-conjectures/issues/111)
