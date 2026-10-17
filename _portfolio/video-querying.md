---
title: "WayPoint: Robust Spatio-Temporal Video Querying"
excerpt: "An auditable pipeline for translating a natural-language video request into predicates, candidate tracks, and ranked clips."
collection: portfolio
permalink: /portfolio/video-querying/
date: 2026-08-01
---

<div class="project-case-study">

<p class="case-kicker">WayPoint · Multimodal video retrieval and query engine · Aug 2026–Present</p>

# From a language request to inspectable video evidence

Video retrieval is easy to describe and difficult to audit. A response such as “here are the clips with a red car turning” is only useful when the system can show what it detected, how it tracked the object, which predicates were enforced, and where the evidence is unreliable.

WayPoint is a retrieval pipeline for that problem. It translates a natural-language request into a structured specification, evaluates it over detector and tracker outputs, uses CLIP embeddings for appearance matching, and returns track-deduplicated top-k candidates rather than a black-box answer.

<div class="case-note"><strong>Scope of the current evaluation.</strong> The implementation and embedding-consistency checks below are complete. They do not establish end-user retrieval accuracy: no human relevance labels, recall@k, or precision@k are reported yet.</div>

## A concrete query

<p class="case-example">Illustrative request: <strong>“Find a red car that turns while moving.”</strong></p>

The language interface compiles the request into a query specification. The exact thresholds are configurable; this example makes the intended semantics explicit:

<pre class="example-spec"><code>{
  "object": { "class": "car", "appearance": "red car" },
  "required": [
    { "motion": "moving", "minimum_speed": "configured threshold" },
    { "trajectory": "turn", "heading_change": "configured threshold" }
  ],
  "temporal": { "same_track": true, "within_clip": true }
}</code></pre>

| Query element | Operational treatment |
| --- | --- |
| Appearance | CLIP text-to-object-crop similarity ranks “red car” candidates. |
| Object class | Detector class is a mandatory filter. |
| Motion and turning | Per-track velocity and heading features supply motion predicates. |
| Spatial / temporal relations | Predicate evaluation is constrained to the relevant track and time window. |
| Returned result | A track-deduplicated top-k list prevents repeated frames from dominating the display. |

## Architecture

<ol class="pipeline-flow">
  <li><strong>Natural-language request</strong><span>DSPy produces a typed query specification instead of sending free-form text directly to a ranker.</span></li>
  <li><strong>Perception records</strong><span>YOLO detections are associated into tracks with BoT-SORT; motion augmentation derives velocity, acceleration, and heading signals.</span></li>
  <li><strong>Semantic records</strong><span>Object crops are encoded with a pinned CLIP ViT-B/32 checkpoint into L2-normalized 512-dimensional embeddings.</span></li>
  <li><strong>Predicate evaluation</strong><span>Class, motion, spatial, and temporal constraints remove ineligible observations before ranking.</span></li>
  <li><strong>Candidate ranking</strong><span>Semantic similarity and predicate scores produce a top-k, deduplicated by track for inspection.</span></li>
</ol>

## Implementation details

### Perception and motion

The perception layer uses YOLO detections and BoT-SORT tracking to make objects addressable over time. A motion augmentation step derives horizontal and vertical velocity, acceleration, and heading while suppressing small bounding-box jitter for stationary objects. This is what makes a request about movement or a turn testable instead of merely textual.

### Semantic matching

WayPoint encodes object crops and query text with the CLIP ViT-B/32 checkpoint, frozen at a pinned model revision. Image and text embeddings are projected to 512 dimensions, stored as float32, and L2-normalized. The service validates tensors at the boundary and uses lazy model loading plus a 256-entry text-embedding cache.

### Constraints before ranking

Mandatory predicates are evaluated before the final top-k list. For example, a car-class filter and a same-track temporal requirement are not allowed to be overridden by a high visual-similarity score. Semantic similarity then ranks the eligible candidates alongside predicate scores. Track deduplication is important because a long observation can otherwise fill a results page with near-identical frames.

Reciprocal-rank fusion is a useful comparison for combining independently ranked signals, but it is not presented here as an implemented or evaluated result. The current page documents the predicate-constrained ranking pipeline that was actually validated.

## Visual inspection

<figure>
  <img src="{{ '/images/waypoint-red-car-topk.png' | relative_url }}" alt="Contact sheet showing track-deduplicated top candidates for a red-car text query">
  <figcaption>Track-deduplicated candidate sheet for a red-car query. It is a visual audit artifact, not a labeled relevance evaluation; detector filters are not relevance labels.</figcaption>
</figure>

<figure>
  <img src="{{ '/images/waypoint-center-crop-loss.png' | relative_url }}" alt="Example showing information lost by an image center crop">
  <figcaption>Center-crop information-loss diagnostic. It highlights why crop context and preprocessing can change what a visual embedding represents.</figcaption>
</figure>

## What the validation run establishes

The completed VIRAT evaluation run was designed to validate the embedding and ranking instrumentation before making retrieval-quality claims.

| Check | Observed result |
| --- | --- |
| Embedding records validated | 16,991 |
| Video / track coverage | 2 videos / 60 tracks |
| Query coverage | 19 prompts across 33 evaluation scopes |
| Recomputed embedding consistency | 32 sampled comparisons; minimum cosine similarity 0.999999999999 against a 0.9999 threshold |
| Ranking records | 487,920 row-level records and 1,562 track-deduplicated records |
| Runtime | 129.13 seconds |
| Human relevance labels | Not collected; no precision, recall, or mAP claim is made |

## Failure modes the artifacts expose

- **Repeated observations:** many frames from one track can dominate a row-level view, motivating track-deduplicated ranking.
- **Crop and preprocessing sensitivity:** a center crop can discard the visual region needed for the text query.
- **Tracking and threshold sensitivity:** short, occluded, or mis-associated tracks can change whether a motion or temporal predicate fires.
- **Semantic ambiguity:** a detector class is only a structural filter; it does not prove that a candidate is relevant to a human’s wording.

## Next evaluation

The next step is a labeled retrieval set with per-query relevance judgments and explicit motion annotations. That will support recall@k, precision@k, mAP, failure slices by object size and occlusion, and comparisons between predicate-constrained ranking and alternative fusion strategies.

</div>
