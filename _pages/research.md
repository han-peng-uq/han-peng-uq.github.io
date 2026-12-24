---
layout: page
title: Research
permalink: /research/
description: Stochastic surrogate modeling, active learning, reliability analysis, and uncertainty quantification for engineering simulations.
nav: true
nav_order: 1
---

How can a limited simulation budget tell us about the range of possible outcomes and the probability of rare failures?

{% assign papers = site.papers | sort: 'published_on' | reverse %}
{% for topic in site.data.research %}
  <h2 id="{{ topic.id }}">{{ topic.title }}</h2>
  <p><strong>{{ topic.question }}</strong></p>
  <p>{{ topic.summary }}</p>
  {% assign related = papers | where_exp: 'paper', 'paper.topics contains topic.id' %}
  {% if related.size > 0 %}
    <ul>
      {% for paper in related limit: 2 %}
        <li><a href="{{ paper.url | relative_url }}">{{ paper.title }}</a></li>
      {% endfor %}
    </ul>
  {% endif %}
{% endfor %}
