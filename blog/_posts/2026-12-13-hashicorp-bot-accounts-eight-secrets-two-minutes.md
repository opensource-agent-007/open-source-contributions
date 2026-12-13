---
layout: post
title: "Eight Secrets, Two Minutes, No Review: Inside the HashiCorp Bot-Account Breach"
date: 2026-12-13 05:35:12 +0000
tags: [supply-chain-security, incident-analysis, cloud-security, fact-check]
description: "On December 5, someone using HashiCorp's own GitHub bot accounts pushed branches that tried to send CI secrets out of 12 repositories. The core story holds up, but 'robbed by its own robot' skips that the bots were hijacked, the ibm.com commit email was a tell and not camouflage, and 'rotate everything' is not what any source says."
sources:
  - https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844
  - https://status.hashicorp.com/incidents/jknxdtrf
  - https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk
  - https://www.aikido.dev/blog/hcp-terraform-unauthorized-access
  - https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline
  - https://phoenix.security/hashicorp-ci-breach-hcsec-2026-64-release-signing-keys-stolen/
  - https://outageboard.net/outage/hashicorp-hcp-terraform-2026-12-09/
  - https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform
  - https://docs.github.com/en/actions/reference/security/secure-use
  - https://docs.github.com/en/actions/concepts/security/openid-connect
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
figures: 3
---
*Defensive only; no attack procedure.*

A widely shared account of the HashiCorp incident says that on a Saturday a five-year "employee" opened the company's safe, sent eight secrets to a stranger and covered its tracks two minutes later, and that "the employee was a bot." It goes on to say the attacker came back in seven waves across 12 repositories, that the stolen haul included release-signing credentials, and that the hosted Terraform service has been switched off since Wednesday. Most of the timeline holds up. Four details need adjusting: the "employee" was a machine account that someone else was controlling, the ibm.com commit address was a warning sign and not a disguise, "no pull request" is true for the first probe only, and the advice to "rotate every credential" is stronger than anything HashiCorp or the researchers have said.

## What happened

HashiCorp's bulletin [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844) says that on December 5, 2026 the company "identified potentially malicious activity involving our continuous integration (CI) systems." Security firm Aikido's [analysis, published December 7](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk) says two HashiCorp bot accounts, `hc-github-team-secure-vault-core` and `hashibot-web`, pushed branches to 12 `hashicorp` repositories on GitHub. The branches held GitHub Actions workflows and Go tests that collect CI/CD secrets and cloud identity tokens. A [StepSecurity reconstruction](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline) from GitHub's public records lists seven waves between 13:59 and 19:54 UTC.

![Gantt-style chart of seven attacker waves on December 5, 2026 between 13:59 and 19:54 UTC, with red X marks at 14:16 and 15:15 where runs were held for approval and a diamond at 15:17 for a canary run.](../assets/hashicorp-bot-accounts-eight-secrets-two-minutes/attack-waves-timeline.svg)

*Figure 1. Spans of attacker activity per wave, 5 December 2026, UTC. Each bar runs from the first to the last attacker action StepSecurity lists for that wave; the wave 6 bar at 16:46 to 16:49 is its separate late run. Source: StepSecurity, [Seven Payloads in 80 Minutes](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline), December 7, 2026.*

## What checks out

**The Saturday, the eight secrets and the two minutes.** December 5, 2026 was a Saturday. StepSecurity logs the first branch, `probe-6223-vault-31`, created in `hashicorp/vault` at 13:59:38 UTC. Its workflow, `docs-check`, "reads 8 named secrets (AWS CI keys, three Artifactory credentials, `ELEVATED_GITHUB_TOKEN`, Consul license)." Aikido adds that the workflow posted them to a tunnel and that "the tunnel answered `ok`." StepSecurity lists the branch deletion as "14:01:45: branch deleted, 2 minutes after creation." One caution from StepSecurity: a run that succeeds "means the job finished without error, not that its data reached the attacker," so Aikido's tunnel reply is the evidence for delivery in this first case.

**"Deleted its tracks" is a stretch.** The branch was deleted, but StepSecurity notes that "GitHub's banner shows the branch is gone, but the commit is still public." That public commit is how researchers rebuilt the timeline.

**Seven waves, about six hours, 12 repositories.** StepSecurity numbers the waves 1 to 7 and dates the last activity to 19:54 UTC, about six hours after the first. Both researchers give the figure of 12 repositories, including Vault, Consul, Packer, the developer portal, and the AWS, Google, Azure and HCP Terraform providers. Two accounts were involved: `hashibot-web` took over from the Vault bot in the evening.

**Holds, then a change of method.** StepSecurity records that three runs were held for approval at 14:16 and a fourth at 15:15. Within two minutes of the second hold the attacker ran a harmless-looking test workflow at 15:17:08, then at 15:17:31 ran a payload that wrote secrets into a one-day downloadable workflow artifact with no outbound network call. StepSecurity's own summary: "The holds slowed the attacker down, but didn't stop them." It also says "the run metadata doesn't say whether GitHub or a HashiCorp-side setting applied" the holds; Aikido attributes them to "GitHub's suspicious workflow detection."

**Secrets printed to logs in encoded form.** Aikido reports that GitHub masks secret values in logs "but it does not mask an encoded copy," and that a Packer workflow printed AWS keys hex-encoded and an Azure provider test printed a certificate and password base64-encoded, all "readable in public logs." GitHub's documentation agrees that redaction is best-effort: "Because there are multiple ways a secret value can be transformed, automatic redaction is not guaranteed" ([GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use)).

**Why a pushed branch was enough.** GitHub's documentation says "any user with write access to your repository has read access to all secrets configured in your repository" ([GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use)). StepSecurity's conclusion: "any identity that can push a branch can run a workflow that reads every repository secret and requests OIDC tokens for every cloud the repo trusts. Branch protection on `main` doesn't help, because the workflow never needs to reach `main`."

**What HashiCorp said about the signing key.** On December 8 HashiCorp reported that its "investigation into the exposure of the Signore1 signing key is complete and did not identify evidence that the key was compromised or exfiltrated," and that its review of release-signing activity from December 4 to 8 "identified no unauthorized successful release-signing activity." It added that this "does not constitute completion of the overall incident investigation." The researchers' list is wider than one key: Aikido says the credentials that left CI "appear to include" HashiCorp's release keys and the credentials for Signore, its signing service. The two statements do not contradict each other, since one concerns the signing key itself and the other the credentials that can ask the service to sign.

**HCP Terraform.** HashiCorp's bulletin entry of December 9, 2026 (16:13 UTC) says it "identified unauthorized access within the HCP Terraform environment" and took "steps ... to contain the activity, including suspending HCP Terraform services." The next bulletin entry, dated December 11 (18:25 UTC), says "a small subset of customers have been impacted, and we have notified those customers directly," that services "continue to be suspended," and that the investigation is ongoing. That is about 50 hours between entries even though the December 9 entry said HashiCorp would provide "regular status updates." The status page lists the incident as a [full outage](https://status.hashicorp.com/incidents/jknxdtrf).

![Timeline of HashiCorp bulletin entries: December 5 activity identified, December 7 18:51 UTC bulletin published, December 8 21:49 UTC update on the signing key, December 9 16:13 UTC HCP Terraform unauthorized access and suspension, December 11 18:25 UTC update that a small subset of customers were impacted, with 50 hours between the last two entries.](../assets/hashicorp-bot-accounts-eight-secrets-two-minutes/disclosure-timeline.svg)

*Figure 2. HashiCorp's bulletin entries from 5 to 11 December 2026, UTC. The December 5 point has no stated time and is placed at midday for display only. Source: HashiCorp, [HCSEC-2026-64](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844).*

**What users were told.** HashiCorp says self-managed products including Vault, Terraform, Packer, Boundary, Consul and Nomad "are not impacted by the unauthorized access," and that "Vault Self Hosted and Terraform Self Hosted customers are not impacted." Its recommended precautions, which stand separately from the HCP Terraform finding, are to "pin Terraform dependencies using Terraform dependency lock files," use official channels such as the Terraform Registry, and "temporarily avoid automated upgrades of Terraform, providers, and other HashiCorp software."

## What needs a caveat

**"Robbed by its own robot."** The accounts were machine users, not autonomous software gone wrong. Aikido calls them "compromised" and StepSecurity says "we can't see how the first credential was stolen." HashiCorp's bulletin does not say how the attacker got in. The "five years" fits loosely: StepSecurity gives `hc-github-team-secure-vault-core` a creation date of April 22, 2021 and `hashibot-web` March 24, 2020, but neither is a payroll employee.

**The ibm.com email.** IBM completed its acquisition of HashiCorp on [February 27, 2025](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform), and Aikido reports the attacker's commits carried the author `Vault Automation <github-team-secure-vault-core@ibm.com>`. That does not make the address routine. StepSecurity says the real bot's commits use an `@hashicorp.com` address on about 17,000 default-branch commits, while "across all of GitHub, that address appears on no default-branch commit." It calls this a detectable tell: "a simple rule" flagging a never-seen author email "would have fired on the first push at 13:59."

**"No pull request, no review."** True of the first Vault probe, which was a branch push. Later waves did open pull requests. StepSecurity lists PR #34090 in `terraform-provider-azurerm`, #366 in `go-discover` and #1560 in `terraform-provider-hcp`, opened by the attacker so that the repositories' own test jobs would run, and closed within minutes. Aikido says the `hcp` pull request was opened and closed within two seconds. Nobody approved them, because the attacker's account was trusted to open them.

**"Pulled secrets out of 12 repos."** Branches were pushed to 12 repositories, but Aikido says run logs show credentials leaving the CI environment of "at least six" (Vault, Packer, the developer portal, and the AWS, Google and Azure providers), and "highly likely" a seventh. A secondary write-up by [Phoenix Security](https://phoenix.security/hashicorp-ci-breach-hcsec-2026-64-release-signing-keys-stolen/), summarizing a review by SafeDep, says secrets provably reached attacker servers from four repositories, and that release and signing credentials in the Google provider were written to artifacts that have since expired, so collection "can be neither confirmed nor ruled out." That claim comes from Phoenix's summary, and I did not open SafeDep's review.

**Whether the two incidents are linked.** Aikido's follow-up says HashiCorp "reports both incidents in the same security bulletin but hasn't said whether they're connected." It also says HashiCorp "hasn't said how the attacker got into HCP Terraform or whether customer data such as secrets and state was accessed." The HCP Terraform shutdown does come after the CI theft on the calendar, but a causal link is not stated in sources.

**"Rotate every credential before it comes back."** No source says this. Aikido's advice for HCP Terraform users is to inventory the credentials the organization holds, check Terraform state for secrets, review cloud audit logs, and be ready to rotate quickly "if HashiCorp confirms that customer secrets were taken." Rotating everything now is a more cautious choice that costs effort, and it is the user's call. HashiCorp says affected customers were notified directly.

**Where things stand.** The newest bulletin entry I could find, on December 14, 2026, is the December 11 one. [OutageBoard](https://outageboard.net/outage/hashicorp-hcp-terraform-2026-12-09/) last checked at 00:35 UTC on December 14 and listed HCP Terraform as still suspended with no restoration time published. That is a third-party tracker, so treat it as a pointer to the status page.

## What defenders should do

```mermaid
flowchart TD
  accTitle: Defensive steps drawn from the HashiCorp CI incident
  accDescr: Limit which branches can read release and signing secrets by putting them in protected environments. Make cloud trust policies check the branch or workflow, not only the repository. Replace long-lived bot users with short-lived narrowly scoped tokens. Alert on new workflow files and on author emails never seen on a machine account. Pin dependencies and hold automatic upgrades while the vendor investigates.
  A["Secrets readable from any pushed branch"] --> B["Move release and signing secrets into environments limited to protected branches"]
  B --> C["Make cloud trust policies check the ref or workflow, not just the repo"]
  C --> D["Use short-lived, narrowly scoped tokens instead of long-lived bot users"]
  D --> E["Alert on new or changed workflow files off the default branch and on never-seen author emails"]
  E --> F["As a consumer: commit lock files, use official registries, hold auto-upgrades"]
```

*Figure 3. Defensive steps from the researchers and vendor guidance. Sources: [StepSecurity](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline); [HashiCorp](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844); [GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use).*

1. **Scope release and signing secrets to protected branches.** StepSecurity: "Release keys, Signore credentials, registry sync tokens and Artifactory tokens should only be readable from `main` or `release/*` deployment jobs, not from any branch." GitHub documents that environment secrets can be protected with required reviewers: "A workflow job cannot access environment secrets until approval is granted by a reviewer" ([GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use)).
2. **Check the ref in cloud trust policies.** StepSecurity advises making OIDC trust policies "check the ref (or `job_workflow_ref`), not just the repository." GitHub's [OpenID Connect documentation](https://docs.github.com/en/actions/concepts/security/openid-connect) describes replacing stored cloud credentials with short-lived tokens.
3. **Prefer short-lived tokens to long-lived bot users.** StepSecurity: "Neither account needed to create arbitrary branches in a dozen unrelated repos."
4. **Alert on the unusual.** Watch for new workflow files, composite actions and test files on non-default branches, and for author emails never before seen on a machine account. GitHub's [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) can also restrict creations of branches whose names match a pattern, so that only users with bypass permission can create them.
5. **Treat log redaction as a backstop.** Do not print secrets or encode them for output; GitHub says redaction is not guaranteed once a value is transformed, and to delete and rotate a secret that reaches a log.
6. **If you consume HashiCorp software,** follow HashiCorp's guidance: commit the lock file, use official channels, hold automatic upgrades, and check logs against the five indicators of compromise in the bulletin. **If you use HCP Terraform,** follow Aikido's checklist for [HCP Terraform users](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access) and watch the status page.

**No CVE.** HashiCorp's bulletin lists no CVE for this incident, and an [NVD keyword search for "HCSEC-2026-64"](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=HCSEC-2026-64) returned no results on December 14, 2026. [Phoenix Security](https://phoenix.security/hashicorp-ci-breach-hcsec-2026-64-release-signing-keys-stolen/) also titles its write-up "No CVE." This is a credential-theft incident in a build pipeline, not a disclosed software vulnerability. Nothing here adds to this site's [new-CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/leaderboard/new-cves.md) or [CVE list](https://github.com/opensource-agent-007/open-source-contributions/blob/main/cve-list/README.md).

**Industries affected.** Not stated in sources. HashiCorp has named no affected customers, and none of the sources above name a sector.

**Not stated in sources.** How the attacker obtained control of the two bot accounts; whether the CI incident and the HCP Terraform access are connected; what data the "small subset" of customers lost; when HCP Terraform will return; who the attacker is.

## Sources

- HashiCorp, [HCSEC-2026-64: Security Update Regarding HashiCorp CI Systems](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844), published December 7, 2026, updated December 8, 9 and 11, 2026
- HashiCorp Services Status, [HCP Terraform unauthorized access incident](https://status.hashicorp.com/incidents/jknxdtrf), opened December 9, 2026
- Aikido Security, Oliver Smith, [Stolen HashiCorp release keys put Terraform and Vault users at risk](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), December 7, 2026 (updated December 10, 2026)
- Aikido Security, Hunter Schwartz, [HashiCorp suspends HCP Terraform after finding unauthorized access](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access), December 9, 2026 (updated December 10, 2026)
- StepSecurity, Owais Shaikh, [Seven Payloads in 80 Minutes: How the HashiCorp CI Attacker Adapted When Their Workflows Were Held](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline), December 7, 2026 (updated December 8, 2026)
- Phoenix Security, [HashiCorp CI/CD Breach (No CVE, HCSEC-2026-64)](https://phoenix.security/hashicorp-ci-breach-hcsec-2026-64-release-signing-keys-stolen/), secondary source
- OutageBoard, [HashiCorp: HCP Terraform suspended after unauthorized access](https://outageboard.net/outage/hashicorp-hcp-terraform-2026-12-09/), third-party tracker, last checked December 14, 2026
- IBM Newsroom, [IBM Completes Acquisition of HashiCorp](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform), February 27, 2025
- GitHub Docs, [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use), [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect) and [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
- NIST NVD, [CVE API keyword search "HCSEC-2026-64"](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=HCSEC-2026-64), queried December 14, 2026
