---
title: "SENE: A Novel Manifold Learning Approach for Distracted-Driving Analysis with Spatio-Temporal and Driver Praxeological Features"
category: manuscripts
authors: "Subhajit Bag, Rahul Golder, Sobhan Sarkar, Saptashwa Maity"
venue: "Engineering Applications of Artificial Intelligence"
journal: "Engineering Applications of Artificial Intelligence"
volume: 123
pages: 106332
date: 2023-08-01
link: "https://doi.org/10.1016/j.engappai.2023.106332"
---

## Problem

Distracted-driving data can be high-dimensional, heterogeneous, and weakly labeled. The paper investigates whether a learned low-dimensional representation can support both useful clustering and interpretable safety analysis when spatial, temporal, and driver-praxeological signals are considered together.

## Method

The proposed workflow learns a SENE representation with a siamese autoencoder and applies K-means in the learned space. The analysis combines:

1. a Nevada Department of Transportation case study and four UCI benchmark datasets;
2. clustering-quality measures including Davies–Bouldin Index (DBI) and Silhouette Index (SI);
3. RPI and NPI indicators; and
4. 16 crisp Traffic Safety Risk Assessment (TRSA) rules for inspecting whether clusters correspond to operationally meaningful safety patterns.

## Experimentally supported results

The experiments report clustering-quality improvements under the reported measures and use the TRSA rules to make the resulting groups inspectable. The contribution is a representation-learning, clustering, and interpretability workflow. It is not a 91% predictive-accuracy result and should not be read as a distraction-risk classifier.

## Why it matters

For safety analytics, dimensionality reduction is more useful when analysts can examine whether a cluster maps to meaningful conditions. The paper pairs quantitative clustering checks with rule-based inspection to support investigation and decision making.

[Read the published paper](https://doi.org/10.1016/j.engappai.2023.106332)
