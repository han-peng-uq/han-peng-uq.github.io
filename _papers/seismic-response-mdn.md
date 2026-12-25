---
title: Accelerating seismic response distribution estimation with scalable mixture density network stochastic surrogate models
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
code: https://github.com/zhang64-llnl/mdn-stochastic-surrogate
bibkey: peng2026seismic
featured: true
topics: [stochastic-surrogate-modeling, reliability-analysis, uncertainty-quantification]
abstract: >-
  Accurate seismic risk assessment can be computationally intensive, requiring numerous nonlinear analyses to propagate uncertainties. Surrogate models offer an efficient alternative via emulating the costly structural models. For earthquake engineering applications, a practical strategy to promote efficient emulation is to employ explanatory variables (seismicity characteristics, ground motion features, or their combination) as explicit surrogate inputs, while simultaneously treating the inherent aleatoric variability in ground motion acceleration time-series as latent surrogate model input variables. This results in aleatoric uncertainty in the engineering demand parameter (EDP) predictions, which cannot be captured by standard deterministic surrogates. Stochastic emulation overcomes this challenge by establishing a stochastic input–output mapping to account for the aleatoric uncertainties in the EDP distributions. This study introduces the use of mixture density networks (MDNs) to approximate EDP distributions. Key advantages of MDN are its compatibility with non-replicated training samples and its inherent scalability to high-dimensional inputs, allowing for an easier incorporation of full ground motion features, a significant advantage over many state-of-the-art surrogates. Case studies on two representative structures, evaluated with three different stochastic ground motion models, demonstrate that the proposed MDN-based approach outperforms established stochastic surrogate workhorses. It provides more accurate seismic risk estimates at a substantially lower computational training cost, highlighting its practical utility for complex, real-world seismic applications.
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
