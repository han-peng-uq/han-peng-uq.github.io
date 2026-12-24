---
title: Efficient importance sampling for stochastic simulators using adaptive mixture density networks
description: Adaptive mixture density networks guide stochastic importance sampling for reliability analysis when failure probabilities vary with simulator input.
permalink: /publications/importance-sampling-mdn/
authors: [Han Peng, Jize Zhang]
journal: Structural Safety
year: 2026
published_on: "2026-07"
volume: 121
article_number: 102709
doi: 10.1016/j.strusafe.2026.102709
bibkey: peng2026importance
featured: true
topics: [stochastic-surrogate-modeling, reliability-analysis]
---

{{ page.authors | join: ", " }}

## Paper summary

For a stochastic simulator, repeated runs at the same input can differ in whether they cross a failure threshold. This paper uses mixture density networks to estimate the conditional failure probability and guide an importance-sampling proposal. The framework combines scoring-rule training, an ensemble of surrogate models, and iterative updates to the sampling distribution.

{% include paper-details.liquid %}
