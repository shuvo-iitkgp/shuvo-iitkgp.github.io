---
title: 'SENE: Interpretable Manifold Learning for Clustering'
date: 2023-08-01
permalink: /posts/2023/08/sene-manifold-learning/
tags:
  - Research
  - Manifold Learning
  - Clustering
---

Our paper in *Engineering Applications of Artificial Intelligence* introduces **SENE**, a clustering workflow designed to make a learned low-dimensional representation easier to inspect.

### Method

SENE first maps the input data with a **siamese autoencoder**, then applies **K-means** in the learned representation space. We evaluated the approach on a Nevada Department of Transportation case study and four UCI benchmark datasets. The evaluation combines standard clustering measures—Davies–Bouldin Index (DBI) and Silhouette Index (SI)—with RPI, NPI, and 16 crisp Traffic Safety Risk Assessment (TRSA) rules.

### What the results support

The experiments report clustering-quality improvements under those measures and use the TRSA rules to inspect whether clusters align with operationally meaningful safety patterns. This is a clustering and interpretability result, not a 91% predictive-accuracy claim: the paper does not present SENE as a distraction-risk classifier.

[Read the paper](https://doi.org/10.1016/j.engappai.2023.106332)

### Why it matters

For safety analysis, a compact representation is useful only if analysts can test whether the resulting groups reflect meaningful conditions. SENE pairs representation learning with quantitative cluster checks and rule-based inspection so that the output can support investigation rather than act as an unexplained label.
