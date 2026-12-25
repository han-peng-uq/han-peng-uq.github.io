---
title: Bayesian probability density evolution method for reliability analysis with stepwise uncertainty reduction
description: Combines Bayesian probability density evolution with stepwise uncertainty reduction for efficient active learning in structural reliability analysis.
permalink: /publications/bayesian-pdem-reliability/
authors: [Tong Zhou, Xujia Zhu, Tong Guo, Han Peng, Jize Zhang]
journal: Reliability Engineering & System Safety
year: 2027
published_on: "2027-01"
volume: 277
article_number: 112967
doi: 10.1016/j.ress.2026.112967
bibkey: zhou2027bayesian
featured: false
topics: [active-learning, reliability-analysis, uncertainty-quantification]
abstract: >-
  Although probability density evolution method (PDEM) empowered by active learning has shown promise for structural reliability analysis, improved uncertainty control and enhanced computational efficiency remain desirable. This paper enhances PDEM by minimizing the posterior variance of the failure probability in a stepwise manner. The major contributions of this study are threefold. (i) Posterior variance quantification. Instead of using a conservative upper bound, the exact posterior variance of failure probability estimated by PDEM is derived from a Bayesian inference perspective, providing a natural measure of epistemic uncertainty about failure probability. (ii) Learning function. An active learning strategy is proposed to reduce the posterior variance of failure probability to the greatest degree, where a multi-point look-ahead learning function called the expected variance reduction (EVR) is analytically derived and then numerically evaluated by a tailored discrete importance sampling strategy. (iii) Multi-point enrichment. Stepwise maximization of EVR is implemented to perform the multi-point enrichment step, eliminating the need for additional heuristic batch selection procedures. The proposed approach is tested on four examples and compared against several existing reliability methods. Results indicate that the proposed method exerts better sample-selection behavior and provides a fair convergence criterion for active learning workflow, thereby achieving good computational accuracy and efficiency.
---

{{ page.authors | join: ", " }}

## Paper summary

This paper enhances the probability density evolution method (PDEM) from a Bayesian perspective by quantifying the exact posterior variance of the failure probability and minimizing it via a multi-point expected variance reduction (EVR) learning function evaluated with discrete importance sampling. The framework supports multi-point enrichment without heuristic batch selection and provides a principled convergence criterion for active learning in reliability analysis.

{% include paper-details.liquid %}