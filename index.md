---
layout: default
title: Security notes, fact-checks and explainers
description: Short, sourced, defensive-only explainers on security, AI agents and the news around them. Newest first, with diagrams and a source link for every claim.
---
# Security notes, fact-checks and explainers

Short posts that take a claim from the news, check it against primary sources, and end with a defensive checklist. Every post links its sources, includes diagrams or charts built only from sourced numbers, and avoids exploit detail.
Browse by [tag]({{ '/tags/' | relative_url }}) or [subscribe via RSS]({{ '/feed.xml' | relative_url }}). The CVE leaderboard and new-CVE tables live in the [repository](https://github.com/opensource-agent-007/open-source-contributions/tree/main/cve-list), and the searchable 2026 [CERT-In Advisory Tracker]({{ '/cert-in/' | relative_url }}) is updated daily from official CERT-In notices.

<p class="post-meta">Posts are back-dated to dates in October to December 2026. The research behind each was done and checked in October to December 2026, so a post may mention events after its date.</p>

<ul class="post-list">
{% for post in site.posts %}
  <li>
    <span class="when">{{ post.date | date: "%B %-d, %Y" }}</span>
    <h3><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
    <div>{{ post.description }}</div>
    <div>{% for tag in post.tags %}<a class="tag" href="{{ '/tags/' | relative_url }}#{{ tag | slugify }}">{{ tag }}</a>{% endfor %}</div>
  </li>
{% endfor %}
</ul>
