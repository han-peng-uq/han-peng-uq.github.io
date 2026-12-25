---
layout: about
title: About
seo_title: "Han Peng (HKUST) | Stochastic Surrogate Modeling & UQ"
permalink: /
selected_papers: true
social: true
subtitle: Postdoctoral researcher at <a href="https://cejize.people.ust.hk/team/">AIR Laboratory, HKUST</a>

profile:
  align: right
  image: han-peng-portrait.webp
  image_circular: false
---

I develop stochastic surrogate models for engineering simulations that are expensive to run and can produce different outcomes at the same inputs. These models learn how the distribution of possible responses changes with the inputs.

My research spans [stochastic surrogate modeling]({{ '/research/' | relative_url }}#stochastic-surrogate-modeling), [active learning]({{ '/research/' | relative_url }}#active-learning), [reliability analysis]({{ '/research/' | relative_url }}#reliability-analysis), and [uncertainty quantification]({{ '/research/' | relative_url }}#uncertainty-quantification). I am particularly interested in choosing which simulations to run and estimating the probability of rare failures.

## News

<div class="news">
  <div class="table-responsive">
    <table class="table table-sm table-borderless">
      {% for item in site.data.news -%}
      <tr>
        <th scope="row" style="width: 18%; white-space: nowrap;">{{ item.date }}</th>
        <td>{{ item.text }}</td>
      </tr>
      {% endfor -%}
    </table>
  </div>
</div>
