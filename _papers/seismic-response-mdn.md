---
title: Accelerating Seismic Response Distribution Estimation With Scalable Mixture Density Network Stochastic Surrogate Models
description: Mixture density networks estimate distributions of seismic structural responses from non-replicated simulations and high-dimensional ground-motion inputs.
permalink: /publications/seismic-response-mdn/
authors: [Han Peng, Alexandros A. Taflanidis, Jize Zhang]
journal: Earthquake Engineering & Structural Dynamics
year: 2026
published_on: "2026-03"
volume: 55
issue: 3
first_page: 721
last_page: 742
doi: 10.1002/eqe.70112
bibkey: peng2026seismic
featured: true
topics: [stochastic-surrogate-modeling, reliability-analysis, uncertainty-quantification]
resources:
  - label: DesignSafe data
    url: https://doi.org/10.17603/ds2-ys6d-bp28
  - label: Research code
    url: https://github.com/zhang64-llnl/mdn-stochastic-surrogate
---

{{ page.authors | join: ", " }}

## Paper summary

This study models the distribution of structural responses to earthquake ground motions using mixture density networks. The approach can train on non-replicated simulations and incorporate detailed ground-motion features. The paper evaluates how well the surrogate estimates seismic risk across two structures and three stochastic ground-motion models.

{% include paper-details.liquid %}
