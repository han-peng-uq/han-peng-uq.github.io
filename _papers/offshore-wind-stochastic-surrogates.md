---
title: "Deterministic versus stochastic surrogates for offshore wind turbine reliability analysis: The role of seed-to-seed variability"
description: Compares deterministic and stochastic surrogate paradigms for offshore wind turbine extreme-load and fatigue reliability analysis under seed-to-seed variability.
permalink: /publications/offshore-wind-stochastic-surrogates/
authors: [Xi Zhong, Han Peng, Dongqin Zhang, Xujia Zhu, Carmine Galasso, Jize Zhang]
journal: Structural Safety
year: 2027
published_on: "2027-03"
volume: 125
article_number: 102785
doi: 10.1016/j.strusafe.2026.102785
bibkey: zhong2027deterministic
featured: true
topics: [stochastic-surrogate-modeling, reliability-analysis, uncertainty-quantification]
abstract: >-
  Surrogate models accelerate offshore wind turbine reliability analysis by replacing expensive aeroelastic simulations. Because each simulation is driven by a distinct turbulent-inflow realization, identical environmental conditions produce variable structural responses: a seed-to-seed variability that deterministic surrogates neglect. Whether this affects estimated failure probabilities remains an open question. This study benchmarks four deterministic and four stochastic surrogate architectures trained on OpenFAST simulations of the NREL 5 MW monopile turbine at a typhoon-prone South China Sea site, estimating failure probabilities under both the ultimate limit state (ULS) and the fatigue limit state (FLS). ULS responses exhibit conditional coefficients of variation of 0.1–0.2, an order of magnitude above FLS responses, and this difference propagates directly into reliability estimates: under ULS, deterministic surrogates return much lower (near-zero) failure probabilities than stochastic surrogates, a divergence that follows from the inability of a conditional-mean predictor to generate tail exceedances. Under FLS, temporal averaging over many load cycles compresses conditional variability and all surrogates converge to the same range. Mixture density networks achieve the highest distributional fidelity; other stochastic surrogates offer competitive accuracy at lower cost. Surrogate paradigm is thus consequential for extreme-load limit states and less critical for cumulative-damage limit states.
---

{{ page.authors | join: ", " }}

## Paper summary

Offshore wind turbine simulations exhibit intrinsic seed-to-seed variability under stochastic turbulent inflows. This study benchmarks four deterministic and four stochastic surrogate architectures for ultimate and fatigue limit-state reliability analysis, showing that capturing conditional response distributions is critical for extreme-load limit states, with mixture density networks achieving the highest distributional fidelity.

{% include paper-details.liquid %}