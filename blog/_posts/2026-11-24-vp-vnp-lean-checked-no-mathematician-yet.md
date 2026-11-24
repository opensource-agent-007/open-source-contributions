---
layout: post
title: "VP ≠ VNP: Lean Checked the Formalization, No Mathematician Has Checked the Proof"
date: 2026-11-24 05:35:47 +0000
tags: [formal-verification, ai-research, mathematics]
description: "An AI-written paper and Lean proof claim VP ≠ VNP. What the repository says, what Lean does and does not certify, and expert reactions."
source_reel: https://www.instagram.com/reel/DgHN8GZjznz/
source_creator: "@the_ai_pin"
sources:
  - https://github.com/anthropics/formal-math/tree/main/vp-vnp
  - https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md
  - https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf
  - https://blog.computationalcomplexity.org/2026/11/vp-vnp.html
figures: 2
---
Credit: this post was prompted by [@the_ai_pin](https://www.instagram.com/the_ai_pin/) (The AI Pin)'s reel, [instagram.com/reel/DgHN8GZjznz](https://www.instagram.com/reel/DgHN8GZjznz/), posted November 24, 2026 (UTC; November 23 in US time). The reel carries a "Made with AI" badge, and its presenters sign off as AI-made. It's a fast, mostly accurate summary of a striking announcement, with one mathematical slip. Its own caution — the claim is unconfirmed without expert validation — is the most important line in it.

## What happened

On November 23, 2026, Anthropic added a folder called `vp-vnp` to its public `anthropics/formal-math` GitHub repository. It contains a paper, *VP ≠ VNP over every field*, credited to "Claude (Anthropic)," and a Lean 4 formalisation of the proof ([anthropics/formal-math, vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp)).

The README is short and unusually candid ([README](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md)):

- "The result was discovered by an internal research Claude model."
- "Both were written by AI models, and no human mathematician has checked the proof."
- "Research artifact. Not maintained and not accepting contributions."
- "This does not settle P vs NP."

When I re-checked the repository on November 29, 2026, that wording was unchanged.

## What's being claimed, in plain terms

VP and VNP are the algebraic cousins of P and NP. Instead of Boolean circuits of AND, OR and NOT gates, they concern arithmetic circuits built from additions and multiplications. Roughly, VP is the class of polynomial families that small arithmetic circuits can compute; VNP is a larger class that includes the *permanent* of a matrix. Leslie Valiant conjectured decades ago that the permanent can't be computed by polynomial-size arithmetic circuits — that VP ≠ VNP.

```mermaid
flowchart LR
  accTitle: Where the claimed lower bound sits
  accDescr: Polynomial-size circuits would put the permanent in VP. The paper claims every circuit for the permanent needs more than m to the power c times log m to the one third gates, which is quasipolynomial. The best known upper bounds are exponential.
  A["Polynomial in m: what VP = VNP would need"] --> B["Claimed lower bound: more than m^(c (log m)^(1/3)) gates (quasipolynomial)"] --> C["Best known upper bounds: exponential"]
```

*Figure 2. The claim is "at least this quasipolynomial many gates", which beats any polynomial but is not "more than quasipolynomial". Source: the [paper's abstract](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf) as summarised in this post. Not drawn to scale.*

The paper claims to prove it. Its abstract: every arithmetic circuit computing the permanent of an m × m matrix over the reals "has more than m^(c(log m)^(1/3)) gates, for some constant c > 0 and all sufficiently large m" ([paper.pdf](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf)). The same bound holds "over every field of characteristic other than two," and for a related polynomial, the Hamiltonian cycle polynomial, "over every field." Hence VP ≠ VNP over every field.

## What the reel got right

- **The GitHub drop, the claim and the Claude attribution.** All confirmed by the repository.
- **"No human mathematician checking it" and "not maintained."** Near-verbatim from the README.
- **Limited axioms and an independent kernel.** The README says the axiom check "should name no axiom other than propext, Classical.choice and Quot.sound" — Lean's standard axioms. It adds that the repository's CI "re-checks the proofs with a second, independently written kernel, nanoda." The reel correctly attributes this to the developers.
- **"The absence of expert validation leaves the claim unconfirmed for now."** Exactly right.

## What the reel got wrong

**"More than a quasi-polynomial number of gates."** This inverts the result. The bound — more than m^(c(log m)^(1/3)) gates — is itself quasipolynomial. The paper says its lower bound "is quasipolynomial." Exponential upper bounds are the best known. So the claim is that circuits need *at least* a particular quasipolynomial number of gates. That's faster than any polynomial, which is the half the reel gets right. It isn't "more than a quasi-polynomial."

**The characteristic-2 caveat.** The reel mentions only the permanent. Over fields of characteristic 2, the permanent equals the determinant, which small circuits can compute — that's why the paper uses the Hamiltonian cycle polynomial for "every field."

## What Lean does and doesn't certify

This is the part most coverage skips.

```mermaid
flowchart TD
  accTitle: What Lean certifies and what it does not
  accDescr: The paper states a theorem in mathematics. A Lean file states a formal version of it, and Lean checks the proof of that formal statement using standard axioms and a second independent kernel. No machine checks that the formal statement means what the paper claims, and no human expert has yet confirmed it.
  P["Paper: VP ≠ VNP over every field"] -.->|"is the formal statement faithful?"| S["Statement.lean: formal definitions of circuits, VP, VNP and the bound"]
  S --> K["Lean checks the proof of the formal statement (standard axioms only)"]
  K --> K2["Second, independent kernel (nanoda) re-checks in CI"]
  Q["Gap: no machine checks that the file says what is claimed; no human expert review yet"] -.-> S
```

*Figure 1. What the repository's README says is and isn't verified ([anthropics/formal-math, vp-vnp](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md)). Dotted arrows are the unverified link.*

Lean is a proof assistant. If a Lean proof compiles with only the standard axioms, the proof of the formal statement is very likely valid. The second kernel guards against a bug in Lean itself. That's strong evidence.

But the README is explicit about the gap: "Lean checks the proofs, but no machine checks that this file says what is claimed." Someone has to read `Statement.lean` and confirm that its definitions of circuits, VP, VNP and the bound really match the mathematics in the paper. The paper's own appendix lists the Lean counterparts of its statements and "says where they differ." A subtle mismatch could mean the machine verified something true but different from what the headline claims.

That's exactly the job human experts haven't yet done — at least not by the README's account.

## How experts are reacting

Complexity theorist Lance Fortnow called it "for now, the most important computational complexity result of the year." He also stressed that it doesn't imply the Boolean separation people care most about: "settling the P v NP question remains far out of reach for man or machine" ([Computational Complexity blog, Nov 24](https://blog.computationalcomplexity.org/2026/11/vp-vnp.html)). I haven't found a published expert review confirming the proof as of November 29.

## What it means

If it holds up, an AI model has resolved a decades-old open problem, with a machine-checked proof attached. That would be remarkable. But "if it holds up" is still doing real work. A formal proof shrinks the space for error. It doesn't eliminate the need for someone to check that the right theorem was formalised.

## Takeaway for readers

This isn't a security story, but the reading habit is the same one that matters everywhere in these posts:

1. **Read the source's own disclaimer first.** Here, Anthropic says plainly that no human has checked it.
2. **Separate "verified" from "verified what."** Lean verified the proofs of the formal statements. Whether those statements are the intended theorems is a separate question.
3. **Watch the exact claim.** "A quasipolynomial lower bound" and "more than quasipolynomial" are different results.
4. **Wait for expert review** before treating it as settled.

## Sources

- [@the_ai_pin reel](https://www.instagram.com/reel/DgHN8GZjznz/), posted November 24, 2026 (UTC; November 23 in US time)
- Anthropic, [anthropics/formal-math: vp-vnp](https://github.com/anthropics/formal-math/tree/main/vp-vnp) and [README](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md) (checked November 29, 2026)
- Claude (Anthropic), [VP ≠ VNP over every field](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf)
- Lance Fortnow, [VP ≠ VNP](https://blog.computationalcomplexity.org/2026/11/vp-vnp.html), Computational Complexity blog, November 24, 2026
