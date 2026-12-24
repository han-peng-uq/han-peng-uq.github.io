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
---

{{ page.authors | join: ", " }}

## Paper summary

This paper uses a neural network to predict the parameters of a Gaussian mixture for each simulator input. The resulting surrogate estimates an entire conditional distribution and can be trained without repeated runs at each training input. The study evaluates how regularization and hyperparameter selection affect performance on numerical and engineering examples.

{% include paper-details.liquid %}
