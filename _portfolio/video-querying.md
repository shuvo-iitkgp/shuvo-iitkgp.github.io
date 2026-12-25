
---
title: "WayPoint: Multimodal Video Query Engine"
excerpt: "I work on query processing for finding video moments that match a sequence of events."
collection: portfolio
permalink: /portfolio/video-querying/
date: 2026-08-01
---

**Georgia Tech · Graduate Researcher, D2I Lab · August 2026 to present**

Multimodal search · Video retrieval · Query processing · Temporal reasoning

I work on WayPoint with Professor Kexin Rong in Georgia Tech’s Data to Insights Lab. The project explores how a person can describe an event in words and find the moments in a video that support their request.

## Example query

“Find a car that stops, starts moving again, and then accelerates.”

<ol class="frames" aria-label="Illustrative sequence for a video query">
  <li><i aria-hidden="true"></i><span>Stops</span></li>
  <li><i aria-hidden="true"></i><span>Starts moving</span></li>
  <li><i aria-hidden="true"></i><span>Accelerates</span></li>
</ol>

A useful result needs evidence that the same car performed those actions in order. My contribution is on the query-processing side, where appearance, motion, and time determine whether a clip addresses the request.

## Research questions

I’m interested in how video search can account for missed detections, uncertain object tracks, and repeated observations of the same event. These issues matter when several candidate clips look similar but only one shows the full sequence.

[Read my research overview](/research/) · [Read about evaluating video retrieval](/posts/2026/10/auditable-video-retrieval/)
