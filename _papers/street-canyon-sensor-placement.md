---
title: Physics-informed sensor placement for street canyon wind field reconstruction
description: Physics-informed optimal sensor placement framework for reconstructing urban street canyon wind fields from sparse measurements.
permalink: /publications/street-canyon-sensor-placement/
authors: [Wenjun Jiang, Daniel Ziyue Peng, Bo Liu, Han Peng]
journal: Sustainable Cities and Society
year: 2026
published_on: "2026-07"
volume: 148
article_number: 107561
doi: 10.1016/j.scs.2026.107561
bibkey: jiang2026sensor
featured: false
topics: [active-learning, uncertainty-quantification]
abstract: >-
  Urban wind field reconstruction plays a critical role in pedestrian wind comfort assessment, pollutant dispersion analysis, and urban wind environmental management. However, experimental and field measurements are inherently sparse due to the high cost and limited deployability of sensors, making accurate reconstruction of high-resolution wind fields challenging. Existing optimal sensor placement (OSP) strategies are predominantly data-driven and often neglect the governing physical laws of fluid flow, which can result in physically suboptimal sensor configurations. This study proposes a physics-informed sensor placement framework that tightly couples optimal sensor selection with wind field reconstruction using Physics-Informed Neural Networks (PINNs). Specifically, a greedy active learning strategy is developed, where sensor locations are iteratively selected based on CFD-based reconstruction errors and the geometric importance of latent features learned by the PINN, while enforcing spatial separation constraints to ensure practical deployability. The proposed framework is evaluated using high-fidelity Reynolds-averaged Navier–Stokes simulations of a two-dimensional street canyon. Results demonstrate that the proposed framework achieves high reconstruction accuracy for both streamwise and vertical velocity components with a limited number of sensors. Compared with random sampling, QR pivoting, and conventional wind tunnel sensor configurations, the framework produces superior reconstruction accuracy. The proposed framework offers a scalable pathway toward physics-consistent sensor deployment in urban environments and has potential for applications in urban wind environmental assessment.
---

{{ page.authors | join: ", " }}

## Paper summary

This work couples optimal sensor placement with urban street canyon wind field reconstruction using Physics-Informed Neural Networks (PINNs). A greedy active learning strategy iteratively selects sensor locations based on CFD reconstruction errors, PINN latent feature importance, and spatial separation constraints, achieving higher reconstruction accuracy than data-driven baselines under limited sensing budgets.

{% include paper-details.liquid %}