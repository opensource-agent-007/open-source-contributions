---
layout: post
title: "NTUSER.MAN Is Rare for a Reason: A Detection Checklist"
date: 2026-11-24 15:40:22 +0000
tags: [windows, detection-engineering]
description: "A rarely used Windows profile file can hide from registry-write monitoring. Why defenders should care and a five-point hunting checklist."
source_reel: https://www.instagram.com/reel/DgITIMNnLJh/
source_creator: "@cybersecurityday"
sources:
  - https://www.linkedin.com/posts/johnhammond010_video-demo-of-the-ntuser-dot-man-trick-i-activity-7417566488477466625-Q7CD
  - https://deceptiq.com/blog/ntuser-man-registry-persistence
  - https://learn.microsoft.com/en-us/windows/win32/shell/mandatory-user-profiles
  - https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/persistence_suspicious_user_mandatory_profile_file
figures: 2
---
Credit: this post was prompted by a reel posted by [@cybersecurityday](https://www.instagram.com/cybersecurityday/), [instagram.com/reel/DgITIMNnLJh](https://www.instagram.com/reel/DgITIMNnLJh/), on November 24, 2026. It's labelled "Part 27/29 — NTUSER.MAN" under the caption "What hackers don't want you to know." The 60-second clip is the closing section of a video by security researcher John Hammond. Hammond shared a video demo of "the NTUSER dot MAN trick" on January 15, 2026, crediting DeceptIQ ([John Hammond on LinkedIn](https://www.linkedin.com/posts/johnhammond010_video-demo-of-the-ntuser-dot-man-trick-i-activity-7417566488477466625-Q7CD)). The clip's on-screen text comes from DeceptIQ's write-up, which credits Windows researcher "Jonas L."

The clip itself is defensive: it's the detection advice and the sign-off. This post stays there. It explains why defenders should care about a rare Windows file and how to hunt for it. It doesn't explain how the technique works.

## What the clip said

Hammond's advice, picked up mid-sentence: check "across every potential user profile on the file system" whether this file exists. It "could even exist as a strange .man file somewhere else." In Active Directory environments, "take a look at that profile path." And: "You should not really see these. They are very rare in modern environments outside of kiosk or shared workstation configurations. Definitely dig into it."

## What NTUSER.MAN is

It's a legitimate, long-standing Windows feature. Microsoft's documentation describes a mandatory user profile as "a special type of pre-configured roaming user profile that administrators can use to specify settings for users." Users can change their desktop, "but the changes are not saved when the user logs off." The `.man` extension "causes the user profile to be a read-only profile" ([Microsoft Learn](https://learn.microsoft.com/en-us/windows/win32/shell/mandatory-user-profiles)). Kiosks, training rooms and shared machines use it so every session starts clean.

DeceptIQ's research, titled "Registry Writes Without Registry Callbacks," explains why defenders should care. Settings that arrive through this file don't pass through the normal registry-write path that many monitoring tools watch ([DeceptIQ](https://deceptiq.com/blog/ntuser-man-registry-persistence)). So a rarely used admin feature becomes a quiet place to hide something. I'm not going further into how.

## The detection checklist

The clip's on-screen slide reproduces DeceptIQ's detection section. Monitor for:

```mermaid
flowchart TD
  accTitle: Triage flow for a mandatory-profile file
  accDescr: When an NTUSER.MAN file is found, check whether it belongs to a documented kiosk, lab or shared-workstation deployment. If so, allowlist it. If not, investigate by correlating file writes, hive-load events, logon activity and any change to the profilePath attribute in Active Directory.
  F["NTUSER.MAN or .MAN file found, or file write observed"] --> D{"In a documented kiosk, lab or shared-workstation deployment?"}
  D -->|"yes"| A["Allowlist and keep monitoring"]
  D -->|"no"| I["Investigate: rare outside those deployments"]
  I --> C1["Correlate with hive-load events and logons for that user"]
  I --> C2["Check AD profilePath changes for that user"]
  I --> C3["Check who can write to the roaming-profile share"]
```

*Figure 1. The defensive checklist from this post as a triage flow. Detection items are from DeceptIQ's detection section ([DeceptIQ](https://deceptiq.com/blog/ntuser-man-registry-persistence)); Elastic ships a [prebuilt rule](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/persistence_suspicious_user_mandatory_profile_file).*

1. "File writes to NTUSER.MAN in any profile directory"
2. "File writes to NTUSER.MAN on roaming profile shares"
3. "Existence of .MAN files outside expected mandatory profile deployments"
4. "Modifications to the profilePath attribute on AD user objects"
5. "Hive load events correlating with unexpected .MAN files"

And the line Hammond reads out: "Mandatory profiles are rare in modern environments. Outside of kiosk or shared workstation configurations, their presence warrants investigation."

Elastic ships a prebuilt detection rule for this, "Potential Persistence via Mandatory User Profile." It's rated medium severity, references DeceptIQ, and is tagged low-noise ([Elastic](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/persistence_suspicious_user_mandatory_profile_file)).

## What the clip got right

- **Hunt across every profile.** Correct, and the core of the guidance.
- **Look beyond the obvious location.** The checklist explicitly includes roaming profile shares and stray `.MAN` files.
- **Check the AD profile path.** Changes to where a user's profile loads from are a legitimate thing to audit.
- **Rare outside kiosks and shared workstations.** This matches Microsoft's description of the feature's purpose and DeceptIQ's wording almost exactly. (The transcript heard "short workstation"; the slide says "shared workstation.")

## What needs softening

**"The only indicator for local persistence is the file write."** That line is on the clip's slide, quoted from DeceptIQ. The important half is right: registry-write telemetry won't see it. But "only" is too strong. The same slide lists hive-load events as something to correlate, and AD profile-path changes are another signal. Treat the file write as the highest-fidelity breadcrumb, not the only one.

**"What hackers don't want you to know."** The account's framing is clickbait. Hammond's clip is ordinary defensive advice about a documented Windows feature. The caption also says the previous part in the series drew a platform strike. Whatever that part contained, this one is detection guidance.

## What it means

The broader lesson is about blind spots. Most monitoring watches the paths attackers usually take. Legitimate, rarely used features can create paths around that monitoring. The defence isn't to memorise every trick. It's to know what normal looks like in your own estate, so that something rare stands out.

```mermaid
flowchart LR
  accTitle: Hunt once, then monitor
  accDescr: First find out whether you use mandatory profiles. Then hunt once across profile directories and roaming shares, then add continuous file-creation monitoring and alert on anything outside the documented list.
  U["Do we use mandatory profiles? Document where"] --> H["Hunt once: all profile directories and roaming shares"] --> M["Monitor continuously: file creation, hive loads, profilePath changes"] --> AL["Alert on anything outside the documented list"]
```

*Figure 2. A repeatable programme: know what normal looks like in your own estate so that something rare stands out.*

If your organisation doesn't use mandatory profiles, any NTUSER.MAN file is worth a look. If you do use them, you should know exactly where, and alert on anything outside that list.

## Defensive takeaway

1. **Find out whether you use mandatory profiles.** Ask the desktop or VDI team. Document the kiosk, lab and shared-workstation deployments that legitimately use them.
2. **Allowlist those, alert on the rest.** Any NTUSER.MAN file outside the documented deployments should be investigated.
3. **Hunt once, then monitor.** Run a fleet-wide search for existing NTUSER.MAN files across profile directories and roaming-profile shares, then add continuous file-creation monitoring.
4. **Audit profilePath changes in AD.** Unexpected changes to where a user's profile loads from deserve review.
5. **Correlate.** Pair file events with hive-load events and logon activity for the affected user.
6. **Use existing content.** If you run Elastic, enable the prebuilt rule. Otherwise, adapt the DeceptIQ checklist to your EDR or SIEM.
7. **Protect profile shares.** Limit who can write to roaming-profile locations.

Rare is the point. When a feature almost nobody uses shows up, find out why.

## Sources

- [@cybersecurityday reel](https://www.instagram.com/reel/DgITIMNnLJh/) (clip of John Hammond), posted November 24, 2026
- John Hammond, [LinkedIn post sharing his NTUSER.MAN video demo](https://www.linkedin.com/posts/johnhammond010_video-demo-of-the-ntuser-dot-man-trick-i-activity-7417566488477466625-Q7CD), January 15, 2026
- DeceptIQ, [Registry Writes Without Registry Callbacks](https://deceptiq.com/blog/ntuser-man-registry-persistence)
- Microsoft Learn, [Mandatory User Profiles](https://learn.microsoft.com/en-us/windows/win32/shell/mandatory-user-profiles)
- Elastic, [Potential Persistence via Mandatory User Profile](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/persistence_suspicious_user_mandatory_profile_file) (prebuilt detection rule)
