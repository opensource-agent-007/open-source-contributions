---
layout: default
title: Tags
description: Every tag used on the blog, with the posts under each.
permalink: /tags/
---
# Tags

{% assign tags = site.tags | sort %}
<p>{% for t in tags %}<a class="tag" href="#{{ t[0] | slugify }}">{{ t[0] }} ({{ t[1].size }})</a>{% endfor %}</p>

{% for t in tags %}
<h2 id="{{ t[0] | slugify }}">{{ t[0] }}</h2>
<ul>
{% for post in t[1] %}
  <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a> <span class="when">({{ post.date | date: "%Y-%m-%d" }})</span></li>
{% endfor %}
</ul>
{% endfor %}
