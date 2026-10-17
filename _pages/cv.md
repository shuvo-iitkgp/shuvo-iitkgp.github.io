---
layout: archive
title: "Academic CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

<div class="cv-download">
  <a class="btn btn--primary" href="{{ '/files/Subhajit_Bag_Resume_oct26.pdf' | relative_url }}" download>Download the academic CV (PDF)</a>
  <p>This PDF is the current, printable version of my CV (updated October 2026).</p>
</div>

## Summary

Applied machine-learning practitioner working on generative AI, retrieval, and evaluation. My current work focuses on auditable multimodal video querying: translating natural-language requests into inspectable predicates over detections, tracks, motion features, and visual embeddings.

## Education

- **M.S. in Computer Science**, Georgia Institute of Technology, Aug 2025–May 2027<br>
  GPA: 4.0 / 4.0
- **B.Tech. in Chemical Engineering; Minor in Mathematics and Computing**, Indian Institute of Technology Kharagpur, Jun 2019–May 2023<br>
  CGPA: 8.83 / 10

## Experience

### Agentic AI Intern — Zoox

*May–Aug 2026 · Foster City, CA*

- Developed an agentic knowledge-base framework for CAD workflows, document retrieval, and LLM tool calling into SAP systems.
- Built an 84-question benchmark across five evaluation dimensions; fully correct and source-grounded responses improved from 50/84 (59.5%) to 62/84 (73.8%).
- Applied LoRA/QLoRA to more than 500 Confluence documents and packaged evaluation workflows with Kubernetes, regression testing, and experiment tracking.

### Analyst, AI Labs / Global Decision Science — American Express

*Jun 2023–Jul 2025 · Gurugram, India*

- Built RAG and agentic-assistant prototypes for business workflows.
- Contributed model-evaluation and governance processes supporting more than 290 teams, reducing validation turnaround by 30%.
- Implemented CUDA-accelerated Data Shapley workflows for more than one million samples, reducing compute cost by 50%.
- Developed distributed training and hyperparameter-optimization workflows that improved Gini by 1–2% and reduced training complexity by 30%.

### Software Engineering Intern — Truminds Software Systems

*May–Jul 2022 · Bengaluru, India*

- Built telemetry and low-latency inference workflows over more than 1 TB/day.
- Reduced a server tunnel-down diagnosis workflow from minutes to under two seconds, cutting diagnosis time by more than 95%.

## Current research

### WayPoint — Multimodal Video Retrieval and Query Engine

*Aug 2026–Present*

- Translate natural-language requests into structured, spatio-temporal specifications over detected and tracked objects.
- Use normalized 512-dimensional CLIP embeddings over object crops alongside semantic appearance, motion, proximity, and temporal predicates.
- Validate embedding determinism, cache behavior, and sensitivity to thresholds, crop context, and tracking errors. See the [research case study]({{ '/portfolio/video-querying/' | relative_url }}) for implementation and evaluation scope.

### Data4Good — LLM Factuality Evaluation System

*Oct 2025–Jan 2026 · Team lead*

- Led a first-place Data4Good US East regional team (1st of 1,016) developing an NLI-, retrieval-, and human/LLM-adjudication pipeline for educational-answer factuality.
- Achieved 95% balanced accuracy on held-out evaluation data.

## Skills

- **Programming and ML:** Python, PyTorch, CUDA, SQL, scikit-learn, distributed training, hyperparameter optimization
- **Generative AI and retrieval:** RAG, LLM evaluation, agentic workflows, LoRA/QLoRA, CLIP embeddings
- **Systems and data:** Kubernetes, Git, experiment tracking, data pipelines, model governance

## Publications

<ul>{% for post in site.publications reversed %}
  {% include archive-single-cv.html %}
{% endfor %}</ul>

## Projects and hackathons

<ul>{% for post in site.portfolio reversed %}
  {% include archive-single-cv.html %}
{% endfor %}</ul>
