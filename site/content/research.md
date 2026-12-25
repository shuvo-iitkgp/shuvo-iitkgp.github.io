---
title: Research
description: How I study video search and query optimization at Georgia Tech's Data to Insights Lab.
---
# Finding moments in video

Imagine searching thousands of hours of video for a car that comes to a stop, starts moving, and speeds up. A useful system has to find the right car, check those actions in order, and show which moments support the answer.

I work on that problem with Professor Kexin Rong in Georgia Tech's Data to Insights (D2I) Lab. My broader question is how databases can represent, search, and reason over information that AI extracts from the world.

## WayPoint · Ongoing master's research

I work on WayPoint's query and ranking pipeline. Computer vision converts video into searchable descriptions, including where detected objects appear, which detections belong to the same object, and what those objects look like. A query can then ask for a sequence of events and put conditions on the time between them.

<div class="pipeline" role="group" aria-label="Video query architecture">
  <details><summary>01 · Track objects</summary><p>A detector marks cars in each frame. A tracker links detections that belong to the same car, so the next step can reason about how it moves.</p></details>
  <details><summary>02 · Interpret the query</summary><p>The query describes a sequence of events. The engine translates it into conditions on what the car looks like, what it does, and when each event happens.</p></details>
  <details><summary>03 · Find matching moments</summary><p>The engine checks which tracks satisfy the conditions. A car that only speeds up may satisfy one condition but cannot satisfy the whole sequence.</p></details>
  <details><summary>04 · Rank and return clips</summary><p>The engine ranks eligible candidates and identifies supporting frames. Grouping repeated observations helps keep one car from occupying several result slots.</p></details>
</div>

### Questions I'm investigating

- Can the engine skip groups of candidate moments while still returning exactly the same top results?
- How should it combine what an object looks like with how it moves?
- How do errors in detection and tracking change which moments get returned?
- How much work goes into repeatedly scoring near-identical matches?

<details><summary>Technical details</summary>

I work with natural-language-to-spec conversion, spatial and temporal predicates over object tracks, and ranking with visual and motion evidence. I compare ranked retrieval strategies against exhaustive scoring and study when a provable upper bound can rule out candidate completions. I also study why finding a set of distinct clips can require examining many more raw matches than a plain top-K query.

</details>

### Validation so far

In one completed engineering validation, I checked 16,991 embedding records and tested whether recomputing them gave deterministic results. That checks the embedding pipeline. Human relevance labels are a separate next step for evaluating whether retrieved clips answer the query.

[Detailed WayPoint case study](/portfolio/video-querying/) · [Try exact top-K search](/playground/) · [Read the validation notebook](/posts/2026/10/auditable-video-retrieval/) · [View published work](/publications/)
