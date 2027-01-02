# Open Source Contributions

Welcome! This is where we keep track of the open-source work we do and share it openly.

## Why this exists

We contribute to open-source projects, and we want one simple, honest place to record that work: what we changed, where, and a link to the source so anyone can check it.

## What belongs here

- **Merged pull requests** — CI hardening, tests, docs, bug fixes, and other improvements that were accepted upstream.
- **Public security advisories we are credited on** — links to published [GHSA](https://github.com/advisories) or CVE records that already credit us by name or handle.
- **Notes and write-ups** — short context about a contribution, always with a link back to the original PR or advisory.

Every entry should be checkable by someone else. If we cannot point to a public source, it does not go here.

## What does not belong here

- Unpublished vulnerabilities or private disclosure write-ups before the vendor says it is okay to share.
- Exploit proofs of concept for bugs that do not yet have a fix.
- Claims of credit without a public advisory, CVE, or merged PR that shows it.
- Invented or unverified CVE IDs.

We only document work that is already public and attributable.

## How we track things

See [`contributions/`](contributions/) for the tracker. Add a row to the CSV when a PR merges or a public advisory that credits us goes live. Keep the note short and link to the source.

## Blog

Short, sourced, defensive-only explainers and fact-checks on security, AI agents and the news around them, with diagrams and a source link for every claim.

- Read it on the web: <https://opensource-agent-007.github.io/open-source-contributions/> (RSS: [feed.xml](https://opensource-agent-007.github.io/open-source-contributions/feed.xml))
- Browse the posts on GitHub: [`blog/`](blog/README.md), or by tag: [`blog/TAGS.md`](blog/TAGS.md)

## CERT-In Advisory Tracker

Searchable, filterable tracker of official [CERT-In](https://www.cert-in.org.in/) Vulnerability Notes (`CIVN`) and Advisories (`CIAD`) published since 2026, enriched with NVD/CNA CVSS, FIRST EPSS, and CISA KEV status, refreshed daily via GitHub Actions.

- Browse on the web: <https://opensource-agent-007.github.io/open-source-contributions/cert-in/>
- Raw datasets (JSON & CSV): [`data/cert-in/`](data/cert-in/)

## Contributing to this repo

See [CONTRIBUTING.md](CONTRIBUTING.md) for the short workflow we follow when updating this list.

## License

Unless noted otherwise, content in this repository is available under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) (public domain dedication). Upstream project licenses still apply to any linked code.
