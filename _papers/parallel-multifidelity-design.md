---
title: Parallel multifidelity design of experiment strategy considering low-fidelity simulation feasibility
description: A sequential design method selects batches of multifidelity simulations while accounting for whether a low-fidelity run is feasible.
permalink: /publications/parallel-multifidelity-design/
authors: [Fei Ding, Han Peng, Jize Zhang, Ahsan Kareem]
journal: "ASCE-ASME Journal of Risk and Uncertainty in Engineering Systems, Part A: Civil Engineering"
year: 2025
published_on: "2025-06"
volume: 11
issue: 2
article_number: "04025012"
doi: 10.1061/AJRUA6.RUENG-1497
bibkey: ding2025multifidelity
featured: false
topics: [active-learning]
abstract: >-
  For computationally demanding engineering applications with variable-fidelity numerical simulators, multifidelity surrogate modeling has emerged as a promising approach to mitigate the computational cost. This paper proposes a novel sequential design of experiments (DoE) approach to efficiently enhance the global predictive accuracy of multifidelity co-kriging surrogate models. To leverage the capabilities of high-performance computing platforms, a parallel updating scheme is proposed for simultaneously identifying multiple experiments. To balance high-fidelity and low-fidelity data acquisition, our proposed DoE simultaneously determines the optimal location and fidelity for each experiment. To address low-fidelity simulation failures due to factors such as coarse mesh and modeling errors, a probabilistic binary classifier is introduced to identify undesirable low-fidelity input regions. Through a series of academic benchmark examples and practical computational fluid dynamics (CFD)–enabled aerodynamic building shape design, the proposed sequential strategy significantly reduces the number of expensive model evaluations while maintaining accurate approximations.
---

{{ page.authors | join: ", " }}

## Paper summary

This paper develops a sequential design strategy for co-kriging models that combine simulations of different fidelities. The method accounts for where low-fidelity simulations are feasible and selects batches of experiments for parallel execution. Benchmark problems and an aerodynamic building-shape example illustrate the approach.

{% include paper-details.liquid %}
