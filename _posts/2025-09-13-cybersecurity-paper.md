---
title: 'Explainable Cybersecurity Risk Assessment with Temporal Events'
date: 2025-11-01
permalink: /posts/2025/11/cybersecurity-dss/
tags:
  - Research
  - Decision Support Systems
  - Explainable AI
---

This *Decision Support Systems* paper studies cybersecurity risk assessment when the timing of events is part of the signal. The study uses time-stamped event data from 190 companies and evaluates the approach across four benchmark datasets.

### Method

The model uses **X-FAMHA**, a factor-analysis-based mechanism for allocating attention heads, to focus the architecture on the most informative factors. Attention visualizations and Shapley-based analyses are used as post-hoc interpretation tools for the model's decisions.

### Results and scope

The paper reports an F1 score of **87.78%** in its experimental setting, along with ablations, runtime analysis, robustness checks, and statistical tests. That result supports the proposed method on the datasets studied; it is not a claim that the system will identify every vulnerability or transfer unchanged to a new organization's security environment.

[Read the paper](https://doi.org/10.1016/j.dss.2025.114526)

### Why it matters

Risk-assessment systems are more useful when practitioners can examine both a score and the signals that influenced it. The work treats interpretability as decision support for review, not as a substitute for security expertise or deployment-specific validation.
