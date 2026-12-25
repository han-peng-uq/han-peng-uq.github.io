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
abstract: >-
  Standard reliability analysis methods typically assume deterministic computational models, where the limit-state function evaluates to a fixed value for any given input. Yet many engineering systems involve stochastic simulators, where repeated evaluations at the same input yield a distribution of outputs, ranging from wind turbine simulation to earthquake engineering applications. This paper presents an efficient framework for reliability analysis of stochastic simulators based on stochastic importance sampling (SIS) that addresses the fundamental challenge of constructing an effective proposal distribution without knowledge of the system’s conditional failure probability. We develop an adaptive surrogate-based importance sampling approach centered on mixture density networks (MDNs), which model conditional output distributions through parametric mixture densities. The framework incorporates three key innovations: training MDNs using the continuous ranked probability score to optimize conditional failure probability estimation; employing ensemble aggregation of MDNs trained on diverse data subsets to enhance robustness; and embedding the surrogate within an iterative scheme that progressively refines the proposal distribution. We validate the framework on benchmark problems and structural reliability analyses under stochastic seismic loading, where the proposed MDN-SIS method achieves significantly improved accuracy and computational efficiency compared to existing SIS approaches.
---

{{ page.authors | join: ", " }}

## Paper summary

For a stochastic simulator, repeated runs at the same input can differ in whether they cross a failure threshold. This paper uses mixture density networks to estimate the conditional failure probability and guide an importance-sampling proposal. The framework combines scoring-rule training, an ensemble of surrogate models, and iterative updates to the sampling distribution.

{% include paper-details.liquid %}
