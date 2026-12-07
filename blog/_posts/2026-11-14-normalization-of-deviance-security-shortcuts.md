---
layout: post
title: "Normalization of Deviance: How Small Security Shortcuts Become Breaches"
date: 2026-11-14 04:17:38 +0000
tags: [security-culture, risk-management, governance]
description: "From Challenger to the shared admin password: how 'nothing happened' becomes policy, and habits that keep exceptions visible and temporary."
source_reel: https://www.instagram.com/reel/DftVC56uO1U/
source_creator: "@scottaltiparmak"
sources:
  - https://books.google.com/books/about/The_Challenger_Launch_Decision.html?id=6f6LrdOXO6wC
  - https://pressblog.uchicago.edu/2016/01/07/the-normalization-of-deviance.html
  - https://govinfo.library.unt.edu/caib/news/report/pdf/vol1/chapters/chapter8.pdf
figures: 2
---
Credit: this post was prompted by [@scottaltiparmak](https://www.instagram.com/scottaltiparmak/)'s reel, [instagram.com/reel/DftVC56uO1U](https://www.instagram.com/reel/DftVC56uO1U/). The reel is short, accurate and pointed at the right audience: security engineers early in their careers. This post adds where the idea comes from and turns it into habits a team can actually use.

Most breaches don't start with a dramatic decision. They start with a small exception that worked. The password got shared to hit a deadline, and nothing happened. The alert was muted because it was noisy, and nothing happened. The contractor kept admin rights after the project, and nothing happened. Each "nothing happened" quietly becomes evidence that it's fine.

## Where the idea comes from

"Normalization of deviance" was coined by sociologist Diane Vaughan in her study of the 1986 Space Shuttle Challenger disaster, *The Challenger Launch Decision: Risky Technology, Culture, and Deviance at NASA*, published by the University of Chicago Press in 1996 ([Google Books](https://books.google.com/books/about/The_Challenger_Launch_Decision.html?id=6f6LrdOXO6wC)).

As the University of Chicago Press summarises it, quoting *The Atlantic*'s Jerry Useem, the phrase describes "a cultural drift in which circumstances classified as 'not okay' are slowly reclassified as 'okay.'" Damage to Challenger's O-rings had been seen after earlier launches. Each time, Vaughan found, the deviation "was redefined as an acceptable risk." Over time, engineers and managers "developed a definition of the situation that allowed them to carry on as if nothing was wrong" — and, crucially, they believed it ([University of Chicago Press blog](https://pressblog.uchicago.edu/2016/01/07/the-normalization-of-deviance.html)).

The concept came back in 2003. The Columbia Accident Investigation Board devoted part of its report's Chapter 8 to the normalization of deviance, comparing how foam strikes on the shuttle, like the earlier O-ring erosion, had come to be treated as acceptable rather than as warning signs ([CAIB Report, Volume I, Chapter 8](https://govinfo.library.unt.edu/caib/news/report/pdf/vol1/chapters/chapter8.pdf)).

The important word is *normalization*. This isn't about reckless people. It's about reasonable people whose sense of "normal" moves, one uneventful exception at a time.

## What the reel got right

The reel's definition is accurate: "When you do something dangerous enough times without consequences, you eventually stop believing it's dangerous." Its three examples are exactly the right ones for security — a shared password, a disabled security control, and "an administrator gets permanent access to something they only needed once." Those are illustrations, not findings from Vaughan's study, but each is a textbook case of the pattern.

```mermaid
flowchart TD
  accTitle: How a security exception becomes the new normal
  accDescr: A small exception is made, nothing bad happens, the lack of consequences is read as evidence of safety, the exception is reclassified as acceptable and becomes the baseline, which makes the next, larger exception easier.
  A["Small exception made (shared password, muted alert, standing admin)"] --> B["Nothing happens"]
  B --> C["'Nothing happened' is read as evidence it's fine"]
  C --> D["Risk reclassified as acceptable"]
  D --> E["New baseline of 'normal'"]
  E --> A
```

*Figure 1. The drift loop behind normalization of deviance, following Vaughan's account of the Challenger launch decision as summarised in this post.*

Its closing advice is the right instinct too: "as a security engineer, you should always be questioning processes."

## Why security is especially prone to it

Security has a feedback problem. When a control works, nothing happens. When a control is missing, usually nothing happens either — until the day it does. So "we skipped it and nothing happened" feels like evidence, when it's often just luck plus a short observation window.

Three other forces make drift worse:

- **Deadlines reward the exception.** The person who shared the password shipped on time.
- **Noise trains people to ignore signals.** An alert that fires falsely ten times teaches the team to mute the eleventh.
- **Temporary is the most permanent state in IT.** Exceptions rarely have an owner or an expiry date, so they stay.

## Turning the idea into habits

"Always question processes" is good advice, but hard to act on. Here are concrete ways a team can catch drift before it becomes the baseline:

```mermaid
flowchart TD
  accTitle: Lifecycle of a security exception
  accDescr: An exception request needs an owner and an expiry date. Access is granted just in time. On expiry the exception is reviewed and either removed or consciously renewed.
  R["Exception requested"] --> O{"Owner and expiry date assigned?"}
  O -->|"no"| X["Don't grant: it's drift waiting to happen"]
  O -->|"yes"| G["Grant just-in-time, not standing, access"]
  G --> E["Expiry reached"]
  E --> V{"Still needed?"}
  V -->|"no"| RM["Remove it"]
  V -->|"yes"| RN["Renew consciously and record why"]
  RN --> E
```

*Figure 2. Habits 1 and 2 as a process: every exception gets an owner, an expiry and a review.*

1. **Give every exception an owner and an expiry.** A firewall rule, an admin grant or a disabled control without a date is a deviation waiting to be normalized. Review expired ones on a schedule.
2. **Prefer just-in-time access to standing access.** If admin rights are granted for a task and removed afterwards, the reel's "permanent access to something they only needed once" can't happen by default.
3. **Replace shared passwords with shared vaults or individual accounts.** Shared credentials hide who did what and never get rotated when someone leaves.
4. **Fix noisy alerts instead of muting them.** If an alert is too noisy to act on, tuning it is the work. Muting it is drift.
5. **Track "near misses."** When something almost went wrong, write it down as if it had. Vaughan's O-ring evidence was a series of near misses treated as successes.
6. **Ask "what would a new hire think?"** Someone fresh to the team sees shortcuts as shortcuts. Make it safe for them to ask why.
7. **Measure the gap between policy and practice.** Periodically compare what the written standard says with what's actually configured. The gap is your normalized deviance.

## The bigger point

The lesson of Challenger and Columbia isn't "people were careless." It's that organisations can drift into danger while every individual step feels reasonable. Security teams are no exception. The defence isn't heroic vigilance; it's building systems where exceptions are visible, owned and temporary, so "nothing happened" stays a lucky outcome instead of becoming a policy.

## Sources

- [@scottaltiparmak reel](https://www.instagram.com/reel/DftVC56uO1U/), the prompt for this post
- Diane Vaughan, [The Challenger Launch Decision: Risky Technology, Culture, and Deviance at NASA](https://books.google.com/books/about/The_Challenger_Launch_Decision.html?id=6f6LrdOXO6wC), University of Chicago Press, 1996
- University of Chicago Press blog, [The Normalization of Deviance](https://pressblog.uchicago.edu/2016/01/07/the-normalization-of-deviance.html), January 7, 2016
- Columbia Accident Investigation Board, [Report Volume I, Chapter 8: History as Cause — Columbia and Challenger](https://govinfo.library.unt.edu/caib/news/report/pdf/vol1/chapters/chapter8.pdf), 2003
