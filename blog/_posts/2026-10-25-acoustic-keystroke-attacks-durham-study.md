---
layout: post
title: "Your Keyboard Has a Voice: What the Durham Acoustic Side-Channel Study Means for Remote Work"
date: 2026-10-25 02:24:03 +0000
tags: [privacy, identity]
description: "A 2023 study recovered keystrokes from sound with 95% per-key accuracy under tight conditions. The caveats, who should worry, and defensive habits."
source_reel: https://www.instagram.com/reel/De5oJe-x_lS/
source_creator: "@harixganesh"
sources:
  - https://arxiv.org/abs/2308.01074
  - https://spectrum.ieee.org/side-channel-attack
figures: 2
---
*Defensive explainer only; this post does not describe how to build such a system.*

Credit: this post was prompted by [@harixganesh](https://www.instagram.com/harixganesh/)'s reel, [instagram.com/reel/De5oJe-x_lS](https://www.instagram.com/reel/De5oJe-x_lS/). The reel's numbers are accurate and it even includes the key caveat. It also ends by offering viewers a step-by-step build guide. This post goes the other way: what the research shows, what it doesn't, and how to protect yourself.

Most people hide their screen when they type a password. Almost nobody thinks about the sound. That gap is the whole point of an acoustic side-channel attack: every key on your keyboard makes a slightly different noise, and microphones are everywhere — in your phone, your laptop, and the video call you're on right now.

## What the research actually found

The study the reel describes is "A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards" by Joshua Harrison (Durham University), Ehsan Toreini (University of Surrey) and Maryam Mehrnezhad (Royal Holloway, University of London). It was posted to arXiv in August 2023 and presented at the 2023 IEEE European Symposium on Security and Privacy Workshops ([arXiv:2308.01074](https://arxiv.org/abs/2308.01074); [IEEE Spectrum](https://spectrum.ieee.org/side-channel-attack)).

![Two bar charts. Left: the study's per-key accuracy was 95 percent with a phone nearby and 93 percent over Zoom. Right: earlier work cited in the paper found touch typing cut recognition accuracy from 64 percent to 40 percent.](../assets/acoustic-keystroke-attacks-durham-study/accuracy.svg)

*Figure 1. Per-key accuracy reported by Harrison, Toreini and Mehrnezhad ([arXiv:2308.01074](https://arxiv.org/abs/2308.01074)) for a single user on a single laptop, and the touch-typing result from earlier work that the paper cites (as summarised in this post). Per-key accuracy is not the chance of recovering a whole password.*

The headline results, from the paper's abstract:

- Trained on keystrokes recorded by a smartphone placed nearby, the classifier identified keys with **95%** accuracy — the authors say this was the highest seen without a language model.
- Trained on keystrokes recorded through **Zoom**, it reached **93%**, a new best for that medium.

At a high level, the approach treats the sound of each key press as an image (a spectrogram) and uses an image-recognition model to tell keys apart. As co-author Ehsan Toreini told IEEE Spectrum, "We considered the acoustic data as an image for the CNN. I think that is the core reason our method works so well."

## What the reel got right — and the part that matters most

The reel's facts check out, including the most important caveat, which it states at the end: "it only works this well after training on that exact keyboard."

IEEE Spectrum spells out how big that caveat is. The models "were trained and evaluated on data collected from the same user typing on a single laptop," an Apple MacBook, and training "requires that key sounds be paired with key labels." It "remains to be seen how effective this attack would be if used on other laptop models in different audio environments and with different users."

Two things to add to the reel:

- **It's a 2023 study.** The reel presents it as fresh. It's still relevant, but it isn't news.
- **95% per key isn't 95% of passwords.** Per-keystroke accuracy compounds across a long password, and real-world typing adds overlapping keys, background noise and the shift key. The paper notes that no surveyed work had succeeded in recognising the release of the shift key amid other keys, which doubles the space of possible characters.

This post doesn't repeat the reel's recipe. The defensive lessons don't depend on it.

## Who should actually worry

For most people, the realistic threat isn't a stranger on a Zoom call. It's someone who can get labelled recordings of *your* typing on *your* keyboard. IEEE Spectrum describes the scenarios researchers raised: an employer that requires typing samples and monitors later, or, as Mehrnezhad put it, "intimate partner violence. An ex-partner or current partner could be a bad actor in that scenario." Those are situations where an attacker has access, time and a target.

```mermaid
flowchart TD
  accTitle: What an acoustic keystroke attacker needs, and which habits remove it
  accDescr: The attack needs a recording of typing, labelled samples from the same keyboard, and typed secrets. Muting the microphone, using a password manager's autofill and enabling multi-factor authentication each remove one requirement or limit the damage.
  N1["A recording of you typing exists"] --> ATK["Acoustic side-channel attack can work"]
  N2["Labelled samples from your keyboard, same laptop and user"] --> ATK
  N3["You type the secret instead of autofilling it"] --> ATK
  ATK --> LOSS["Typed password recovered"]
  H1["Mute the mic when typing secrets"] -.->|"removes"| N1
  H3["Password manager autofill"] -.->|"removes"| N3
  H4["MFA or biometrics"] -.->|"limits damage of"| LOSS
```

*Figure 2. Requirements discussed in this post (per IEEE Spectrum's caveats) and the defensive habits that break each one. High-level only; it is not a build guide.*

For higher-risk roles — executives, journalists, people who type sensitive credentials on calls — the threat is worth taking seriously anyway, because the cost of defending is low.

## What to do

The paper's own mitigation section, plus standard practice:

1. **Don't type passwords on calls.** Mute your microphone before entering a password or PIN during a video call. It's the simplest and most effective habit.
2. **Use a password manager.** Autofill means there's no keystroke sound to capture. This defeats the attack for passwords outright.
3. **Use multi-factor authentication and biometrics.** The paper notes that two-factor authentication — a second device or a biometric check — makes acoustic attacks far less dangerous, and that built-in biometric scanners largely remove the need to type passwords at all.
4. **Prefer random passwords with mixed case over words.** The authors say passwords made of full words are at greater risk, because language models can fill in gaps; random mixed-case strings are harder.
5. **Typing style helps a little.** The paper cites earlier work in which touch typing cut recognition accuracy from 64% to 40%. Not a defence on its own, but it adds up.
6. **For conferencing vendors:** the paper reviews research showing that mixing fake keystroke sounds into transmitted audio when typing is detected was more effective than white noise, and suggests automatic suppression of keystroke sounds as a direction for VoIP software. IEEE Spectrum notes the researchers suggested services like Zoom could add noise or distortion to defeat matching.

Remember that passwords aren't the only thing you type. Messages, search queries and documents are also keystrokes. The biggest protection is simply not to let a recording exist when you're typing something sensitive.

## The bigger point

Side-channel attacks aren't new — IEEE Spectrum notes acoustic attacks date back at least to the 1950s, when British intelligence recorded mechanical encryption devices. What changed is that good microphones and good classifiers are now cheap and everywhere. The defensive habits that follow are cheap too: mute, autofill, and add a second factor.

## Sources

- [@harixganesh reel](https://www.instagram.com/reel/De5oJe-x_lS/), the prompt for this post
- Harrison, Toreini and Mehrnezhad, [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074), arXiv, August 2023
- IEEE Spectrum, [This AI Can Tell What You're Typing Based on the Sound](https://spectrum.ieee.org/side-channel-attack), August 26, 2023 (updated August 30, 2023)
