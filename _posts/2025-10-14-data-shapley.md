---
title: 'Data Shapley: Valuing Training Examples Without Confusing Feature Attribution'
date: 2025-10-15
permalink: /posts/2025/10/data-shapley/
tags:
  - Explainable AI
  - Data Valuation
  - Machine Learning
---

**Data Shapley** asks a data-centric question: how much does each *training example* contribute to a model's utility on a validation objective? In principle, a point's value is its average marginal contribution across subsets of the training set. Computing that quantity exactly requires retraining over many subsets, so practical systems use validation-based approximations and carefully chosen sampling or acceleration strategies.

### Two different Shapley questions

| Method | Unit being valued | Question answered |
| --- | --- | --- |
| Data Shapley | Training examples | Which examples most improve the chosen validation utility? |
| TreeExplainer | Input features of a fitted tree model | Which features contributed to this prediction? |

TreeExplainer is therefore **not** an estimator of training-example Data Shapley values. It can be a complementary diagnostic when examining a prediction from a tree model, but it answers a different question and is not part of the training-example valuation process described here.

### Why training-example values matter

When the utility is defined explicitly, data values can guide dataset curation, identify examples worth auditing, and prioritize expensive labeling or retraining work. They should not be treated as timeless scores: the result depends on the model, the validation metric, the data distribution, and the approximation budget.

The practical goal is not to assign a mystical property to each row. It is to make evidence-based choices about which data to retain, investigate, or collect next.
