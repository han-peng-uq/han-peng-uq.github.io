---
title: "Efficient, scalable emulation of stochastic simulators: A mixture density network based surrogate modeling framework"
description: A mixture density network learns input-dependent response distributions for stochastic simulators without requiring repeated runs at identical inputs.
permalink: /publications/stochastic-emulation-mdn/
authors: [Han Peng, Jize Zhang]
journal: Reliability Engineering & System Safety
year: 2025
published_on: "2025-05"
volume: 257
article_number: 110806
doi: 10.1016/j.ress.2025.110806
bibkey: peng2025emulation
featured: true
topics: [stochastic-surrogate-modeling, uncertainty-quantification]
abstract: >-
  This work focuses on the task of emulating stochastic simulators that generate random results given consistent inputs. Existing stochastic surrogate models can have limitations in characterizing complex output distributions or suffer from data inefficiency and high-dimensionality issues. As a remedy, we propose to introduce Mixture Density Networks (MDNs) as an advanced stochastic surrogate model. Flexible neural networks are utilized to parametrize Gaussian mixture models (GMMs) to capture complex input-dependent output conditional densities. MDNs, like typical neural networks, use multiple layers of nonlinear transformations to effectively manage the potentially high-dimensional or large-volume inputs. Statistically, MDNs eliminate the need for random seed control or replication by directly learning to maximize the training data likelihood. To further enhance MDN model robustness and mitigate over-fitting, we incorporate the hard parameter sharing and variance regularization technique, and Bayesian optimization to search for optimal MDN hyperparameters, unlocking its full potential as stochastic surrogates. The efficacy of our MDN stochastic surrogate model is illustrated through various academic and realistic examples. MDN is demonstrated to be consistently more flexible, accurate, and data-efficient than current stochastic surrogate workhorses.
---

{{ page.authors | join: ", " }}

## Paper summary

This paper uses a neural network to predict the parameters of a Gaussian mixture for each simulator input. The resulting surrogate estimates an entire conditional distribution and can be trained without repeated runs at each training input. The framework incorporates hard parameter sharing, variance regularization, and Bayesian optimization for hyperparameter selection, demonstrating strong accuracy and data efficiency on numerical and engineering examples.

{% include paper-details.liquid %}
