---
title: "What I Validate Before Calling Video Retrieval Reliable"
date: 2026-10-17
permalink: /posts/2026/10/auditable-video-retrieval/
tags:
  - Video Retrieval
  - Computer Vision
  - Evaluation
  - Multimodal ML
---

Natural-language video retrieval often compresses a long chain of decisions into one deceptively simple output: a ranked list of clips. A user asks for “a red car that turns while moving,” and the system returns something that looks plausible. The hard question is whether the result is traceable enough to diagnose when it is wrong.

My current work on WayPoint treats that traceability as a product requirement. The system does not send the user’s sentence directly to a single opaque similarity search. It compiles the request into a structured specification, evaluates the mandatory parts over perception records, and keeps the intermediate artifacts needed to inspect the final ranking.

## The retrieval path

For a request such as “find a red car that turns while moving,” the system separates:

- a car-class constraint from the semantic phrase “red car”;
- motion from appearance, using per-track velocity and heading signals;
- temporal consistency, so the evidence comes from the same tracked object;
- eligibility from ranking, so a high visual-similarity score cannot override a required predicate.

YOLO detections are associated with BoT-SORT tracks. A motion-augmentation stage derives velocity, acceleration, and heading features, while object crops and query text are represented with L2-normalized 512-dimensional CLIP embeddings. The output is then deduplicated by track before presenting top candidates. That last choice matters: otherwise, repeated near-identical frames can make a result page look more confident than it is.

<figure>
  <img src="{{ '/images/waypoint-red-car-topk.png' | relative_url }}" alt="Track-deduplicated candidate sheet for a red-car query">
  <figcaption>A visual audit artifact from the red-car query. It shows candidates to inspect, not human-labeled proof that the ranking is relevant.</figcaption>
</figure>

## What I measured first

Before measuring whether a person agrees with a result, I checked whether the system is handling its own representations consistently. A completed VIRAT validation run covered:

| Instrumentation check | Result |
| --- | --- |
| Valid embedding records | 16,991 |
| Coverage | 2 videos and 60 tracks |
| Query instrumentation | 19 prompts across 33 scopes |
| Recomputed embedding checks | 32 sampled comparisons; minimum cosine 0.999999999999 with a 0.9999 threshold |
| Ranking traces | 487,920 row-level and 1,562 track-deduplicated records |
| Wall-clock runtime | 129.13 seconds |

Those numbers establish that the pinned embedding path, batching, serialization, and instrumentation agree within the specified tolerance. They do not demonstrate semantic retrieval accuracy. There are no human relevance labels in this run, so reporting precision@k, recall@k, mAP, or a success rate would be misleading.

## The most useful failures so far

The validation artifacts reveal several failure modes before any aggregate metric hides them:

1. **Crop context matters.** Center cropping can remove the region that makes an object match the query.
2. **Tracks are not ground truth.** Occlusion, brief tracks, and association errors can change whether a temporal or motion predicate is satisfied.
3. **A detector label is not relevance.** A detected car satisfies a structural filter; it does not establish that the frame is a good answer to “red car.”
4. **Repeated observations inflate confidence.** A long track can dominate a row-level ranking without offering independent evidence.

<figure>
  <img src="{{ '/images/waypoint-center-crop-loss.png' | relative_url }}" alt="Diagnostic showing visual information lost by a center crop">
  <figcaption>A preprocessing diagnostic: the crop operation can discard the part of an image that carries the intended semantic evidence.</figcaption>
</figure>

## What comes next

The next experiment needs a labeled retrieval set, not a larger unlabeled trace. I plan to collect per-query relevance judgments and explicit motion annotations, then report recall@k, precision@k, and mAP alongside slices for small objects, occlusion, query wording, and tracking quality. That will make it possible to compare the current predicate-constrained ranker with alternatives such as reciprocal-rank fusion without turning an implementation choice into an unsupported result.

The detailed [WayPoint case study]({{ '/portfolio/video-querying/' | relative_url }}) documents the architecture, examples, and current evaluation boundary.
