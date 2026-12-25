---
title: "Surrogate modeling of stochastic simulators: A review of methods and applications"
description: A cross-family review of surrogate modeling methods for stochastic simulators, covering distributional flexibility, simulation design, uncertainty quantification, and engineering applications.
permalink: /publications/stochastic-simulators-review/
authors: [Jize Zhang, Han Peng, Matthias G. R. Faes, Bruno Sudret, Alexandros A. Taflanidis, Sang-ri Yi, Xujia Zhu]
journal: arXiv preprint arXiv:2612.16168
year: 2026
published_on: "2026-12"
arxiv: "2612.16168"
bibkey: zhang2026surrogate
featured: true
topics: [stochastic-surrogate-modeling, active-learning, reliability-analysis, uncertainty-quantification]
abstract: >-
  Stochastic simulators produce variable responses at fixed inputs, so engineering analysis needs surrogate models that capture conditional response distributions. Learning these distributions from expensive simulations requires balancing distributional flexibility, simulation design, and computational cost. This review synthesizes methods for surrogate modeling of stochastic simulators. Five questions on the response model, its input dependence, data requirements, fitting criterion, and available predictions organize a cross-family comparison. The review examines how these choices affect simulation budgets, uncertainty estimates, and applications in multifidelity simulation, reliability assessment, sensitivity analysis, and calibration. Parametric distribution models and sparse polynomial approximations can use limited simulation data effectively when their assumptions suit the conditional response distributions. More flexible models accommodate response features that these assumptions cannot capture. Two distinctions guide the synthesis. Accurate conditional marginal distributions do not establish accurate joint responses or trajectories, and intrinsic simulator stochasticity must be distinguished from uncertainty in the fitted emulator. Applications in computational science and engineering illustrate how the target quantity and available simulation budget shape method selection and validation. A practical selection workflow, benchmark candidates, and reporting checklist support comparisons that account for simulation cost and assess distributional and decision-relevant accuracy. Research priorities include adaptive allocation between exploration and replication, reliable tail estimation, uncertainty quantification for flexible generators, and preservation of physical structure and dependence in stochastic fields.
resources:
  - label: arXiv preprint (arXiv:2612.16168)
    url: https://arxiv.org/abs/2612.16168
---

{{ page.authors | join: ", " }}

## Paper summary

This review synthesizes surrogate modeling methods for stochastic simulators—from stochastic Kriging and distributional regression to stochastic polynomial chaos expansions and deep generative models. It compares methods across response modeling, data requirements, fitting criteria, and decision-relevant accuracy, and outlines a practical selection workflow for engineering applications.

{% include paper-details.liquid %}
