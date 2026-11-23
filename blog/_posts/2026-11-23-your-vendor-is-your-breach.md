---
layout: post
title: "Your Vendor Is Your Breach: JPMorgan, Visa and Mastercard's Third-Party Incidents"
date: 2026-11-23 04:01:26 +0000
tags: [third-party-risk, data-breach, cloud-security, phishing]
description: "Three payment giants said the same thing in one week: a vendor was hit. What is confirmed, what is only claimed, and a vendor-access checklist."
source_reel: https://www.instagram.com/reel/DgEeWGHCVGs/
source_creator: "@then0madicit"
sources:
  - https://www.streetinsider.com/Reuters/JPMorgan%2C+Visa%2C+Mastercard+say+third-party+vendors+targeted+in+cyberattack/27373799.html
  - https://www.staradvertiser.com/2026/11/19/breaking-news/jpmorgan-visa-mastercard-report-cyberattacks-on-vendors/
  - https://abcnews.com/US/jpmorgan-chase-reports-cyberattack-party-service-providers/story?id=138287705
  - https://www.bleepingcomputer.com/news/security/vendor-data-breach-exposes-chase-visa-mastercard-customer-info/
  - https://www.cybersecuritydive.com/news/jpmorgan-visa-customer-data-leaked-third-party-hacks/875333/
  - https://breachnews.com/breaches/visa-jpmorgan-chase-n0n-extortion-claims/
figures: 2
---
Credit: this post was prompted by [@then0madicit](https://www.instagram.com/then0madicit/)'s reel, [instagram.com/reel/DgEeWGHCVGs](https://www.instagram.com/reel/DgEeWGHCVGs/). The reel's facts check out. The work here is to add what has come out since, to keep the attackers' claims labelled as claims, and to turn the story into something a security or procurement team can act on.

Three of the biggest names in payments said the same thing in the same week: we weren't breached, a vendor was. That sentence is meant to reassure. For customers, it mostly doesn't change anything. Their name and email address are out either way, and the phishing email that follows will not say which company's supplier lost it.

## What actually happened

On November 19, 2026, Reuters reported that JPMorgan Chase, Visa and Mastercard said third-party vendors had been targeted in a cyberattack ([Reuters via StreetInsider](https://www.streetinsider.com/Reuters/JPMorgan%2C+Visa%2C+Mastercard+say+third-party+vendors+targeted+in+cyberattack/27373799.html)). The three statements, as reported by [ABC News](https://abcnews.com/US/jpmorgan-chase-reports-cyberattack-party-service-providers/story?id=138287705) and [BleepingComputer](https://www.bleepingcomputer.com/news/security/vendor-data-breach-exposes-chase-visa-mastercard-customer-info/):

- **JPMorgan Chase:** "Based on our investigation so far, we believe the attackers accessed certain marketing data held by those vendors, which may include some customer names and email addresses." The bank said there was no disruption to its services and it would contact affected customers where appropriate and offer complimentary credit monitoring. It did not name the vendors or say when the attack happened.
- **Visa:** the incident involved "a third-party service provider in Asia Pacific." "Visa's systems were not involved and were not impacted. No payments data such as card numbers were affected."
- **Mastercard:** a third-party provider incident exposed "a limited amount of email addresses – non-payments information – from a small subset of cardholders enrolled in a specific benefit program." Mastercard said the exposure had been contained.

JPMorgan and Visa both said the incidents were unrelated to the technology disruptions earlier that week; JPMorgan had attributed its own Monday outage to a software bug ([ABC News](https://abcnews.com/US/jpmorgan-chase-reports-cyberattack-party-service-providers/story?id=138287705); [Cybersecurity Dive](https://www.cybersecuritydive.com/news/jpmorgan-visa-customer-data-leaked-third-party-hacks/875333/)).

## What the attackers claim, and what nobody has confirmed

A group calling itself n0n listed all three companies on its leak site on November 16 and posted material it attributed to them ([Star-Advertiser/Reuters](https://www.staradvertiser.com/2026/11/19/breaking-news/jpmorgan-visa-mastercard-report-cyberattacks-on-vendors/)). Reuters said it could not verify the material. SOCRadar told Cybersecurity Dive it saw the posts but had not independently confirmed n0n carried out the attacks, and Sophos's Rafe Pilling said some of the group's claims about major brands "need to be treated with caution" ([Cybersecurity Dive](https://www.cybersecuritydive.com/news/jpmorgan-visa-customer-data-leaked-third-party-hacks/875333/)).

```mermaid
flowchart LR
  accTitle: Suspected vendor access path, not confirmed
  accDescr: According to BleepingComputer, attackers used compromised Qubole credentials between October 14 and 26 to reach customers' AWS environments through IAM roles customers had granted Qubole. Whether Qubole was the vendor for any of the three companies is not confirmed.
  A["Compromised vendor credentials (Qubole suspected)"] --> B["Standing cross-account IAM role granted to the vendor"] --> C["Customer cloud environment"] --> D["Marketing data: names and email addresses"] --> E["Phishing fuel for customers"]
```

*Figure 1. The access path described by BleepingComputer, between 14 and 26 October ([BleepingComputer](https://www.bleepingcomputer.com/news/security/vendor-data-breach-exposes-chase-visa-mastercard-customer-info/)). None of JPMorgan, Visa or Mastercard has named their vendors; this is a suspected path, not a confirmed one.*

There is a plausible vendor in the frame, but it is not confirmed. BleepingComputer reported that n0n had earlier claimed an attack on Qubole, an Idera-owned cloud data analytics company, and that between October 14 and 26 attackers used compromised Qubole credentials to reach customers' AWS environments through IAM roles those customers had set up to grant Qubole access. BleepingComputer describes Qubole as "suspected" to be the provider ([BleepingComputer](https://www.bleepingcomputer.com/news/security/vendor-data-breach-exposes-chase-visa-mastercard-customer-info/)). As of BreachNews's November 23 update, none of the three companies had named their vendors or said whether Qubole was one of them ([BreachNews](https://breachnews.com/breaches/visa-jpmorgan-chase-n0n-extortion-claims/)). This post does not repeat the group's volume or content claims; they are unverified.

## What the reel got right, and what to add

The reel is accurate on the November 19 reporting and on each company's statement. It is also right to end on the question every vendor-risk team should be asking: how quickly can you revoke access?

Two additions sharpen the point. First, if the Qubole link holds, the access path was not a stolen password to a bank. It was a standing cross-account cloud role that customers had granted a supplier. That is exactly the kind of trust relationship that outlives the project it was created for. Second, Sophos told Cybersecurity Dive that in numerous n0n cases the data "appears to have come from third-party providers running marketing, loyalty or concierge programmes." That matches all three statements here: marketing data, an APAC service provider, a benefit program.

## Why "no payment data" is not an all-clear

Card numbers get the headlines because they are directly monetisable. But a list that ties a real name and email address to a premium card or a benefit program is phishing fuel. An attacker can write: "Your [card program] benefit needs re-verification," and it will be about something the reader actually has. The breach doesn't need to include a password to make the next credential theft easier.

That is also why "contained" and "limited" are company-side words. From the customer side, a leaked email address cannot be rotated the way a card can.

## What to do

**If you buy services from vendors that hold customer data:**

```mermaid
flowchart TD
  accTitle: Vendor access lifecycle
  accDescr: Inventory every vendor's standing access, minimise what you send, scope and time-limit cloud roles, practise revocation, write breach notification into contracts, and prepare for phishing follow-up.
  I["Inventory standing access: roles, API keys, SFTP, exports"] --> M["Minimise data sent to each vendor"]
  M --> S["Scope and time-limit cloud roles (specific resources, external IDs, expiry)"]
  S --> R["Practise revoking access in minutes"]
  R --> C["Contract: fast breach notice and log sharing"]
  C --> P["Prepare customer phishing guidance"]
  P --> I
```

*Figure 2. The vendor-risk checklist from this section as a cycle. Review it on a schedule rather than once.*

1. **Inventory standing access.** List every vendor with a cross-account cloud role, API key, SFTP drop or database export. Who created it, what can it read, when was it last used?
2. **Minimise what you send.** Marketing and loyalty vendors rarely need full customer records. Send the fields the campaign needs, tokenise where you can, and set expiry on exports.
3. **Scope and time-limit cloud roles.** Restrict vendor IAM roles to specific resources, require external IDs, and review or expire them on a schedule rather than leaving them open-ended.
4. **Practise revocation.** Have a runbook to cut a vendor's access in minutes — the reel's closing question — and test it.
5. **Write notification into contracts.** Your customers will hear about the breach from you, not the vendor. Know how fast the vendor must tell you, and what logs they must share.
6. **Prepare the phishing follow-up.** If customer emails leak, tell customers what you will and won't ever ask for, and watch for look-alike domains referencing the affected program.

**If you're a cardholder:** treat emails about your card benefits or "account verification" with suspicion for a while, go to the bank or card issuer's site directly rather than clicking links, and use the credit monitoring if JPMorgan offers it to you.

The uncomfortable lesson is in the title. Your customers don't distinguish between your systems and your suppliers'. Your security program shouldn't either.

## Sources

- [@then0madicit reel](https://www.instagram.com/reel/DgEeWGHCVGs/), the prompt for this post
- Reuters via StreetInsider, [JPMorgan, Visa, Mastercard say third-party vendors targeted in cyberattack](https://www.streetinsider.com/Reuters/JPMorgan%2C+Visa%2C+Mastercard+say+third-party+vendors+targeted+in+cyberattack/27373799.html), November 19, 2026
- Honolulu Star-Advertiser (Reuters), [JPMorgan, Visa, Mastercard report cyberattacks on vendors](https://www.staradvertiser.com/2026/11/19/breaking-news/jpmorgan-visa-mastercard-report-cyberattacks-on-vendors/), November 19, 2026
- ABC News, [JPMorganChase, Mastercard, Visa report cyberattack on third-party service providers](https://abcnews.com/US/jpmorgan-chase-reports-cyberattack-party-service-providers/story?id=138287705), November 19, 2026
- BleepingComputer, [Vendor data breach exposes Chase, Visa, Mastercard customer info](https://www.bleepingcomputer.com/news/security/vendor-data-breach-exposes-chase-visa-mastercard-customer-info/), November 20, 2026
- Cybersecurity Dive, [JPMorgan, Visa confirm customer data taken in third-party vendor hacks](https://www.cybersecuritydive.com/news/jpmorgan-visa-customer-data-leaked-third-party-hacks/875333/), November 20, 2026
- BreachNews, [Visa confirms vendor incident as N0n lists JPMorgan Chase](https://breachnews.com/breaches/visa-jpmorgan-chase-n0n-extortion-claims/) (updated November 23, 2026)
