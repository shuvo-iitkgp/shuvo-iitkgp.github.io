---
layout: portfolio-home
permalink: /
title: "Subhajit Bag — Applied ML, Retrieval & Evaluation"
description: "I build auditable multimodal retrieval systems and evaluate generative-AI systems."
author_profile: false
redirect_from:
  - /about/
  - /about.html
---
<section class="home-hero" aria-labelledby="intro-title">
  <div>
    <p class="eyebrow">Applied ML · multimodal retrieval · AI evaluation</p>
    <h1 id="intro-title">I turn language into <span>auditable video retrieval.</span></h1>
    <p class="hero-statement">My current work asks a concrete question: when a user asks for an event in video, can a system expose the detections, tracks, embeddings, and predicates behind its answer?</p>
    <p class="hero-description">I am an M.S. Computer Science student at Georgia Tech. I build retrieval and evaluation systems that connect perception pipelines, structured queries, and evidence-aware model assessment.</p>
    <div class="home-actions">
      <a class="home-button" href="{{ '/portfolio/video-querying/' | relative_url }}">Read the current research <span aria-hidden="true">↗</span></a>
      <a class="home-link" href="{{ '/files/Subhajit_Bag_Resume_oct26.pdf' | relative_url }}" download>Download academic CV (PDF) <span aria-hidden="true">↓</span></a>
    </div>
  </div>
  <figure class="portrait-card">
    <img src="{{ '/images/profile.png' | relative_url }}" alt="Subhajit Bag" width="400" height="440" fetchpriority="high">
    <figcaption><span class="status-dot" aria-hidden="true"></span>M.S. Computer Science · Georgia Tech</figcaption>
  </figure>
</section>

<div class="affiliation-strip" aria-label="Education and selected experience"><span>Georgia Tech</span><span>Zoox</span><span>American Express</span><span>IIT Kharagpur</span></div>

<section class="home-section" id="current-work" aria-labelledby="work-title">
  <div class="section-heading"><div><p class="eyebrow">01 / Current research and recent work</p><h2 id="work-title">Evidence first, then the answer.</h2></div><a class="home-link" href="{{ '/cv/' | relative_url }}">Full experience ↗</a></div>
  <div class="work-grid">
    <article class="work-card research-card">
      <div class="card-topline"><span>WayPoint / current research</span><span>Aug 2026 — Present</span></div>
      <h3>Natural-language video queries that can be inspected.</h3>
      <p class="card-role">Multimodal video retrieval and query engine</p>
      <p>I compile requests into appearance, motion, spatial, and temporal predicates over YOLO detections and tracked objects, then rank candidate clips with CLIP embeddings and predicate scores.</p>
      <p>A completed validation run checks 16,991 embedding records and deterministic recomputation behavior; human relevance labels are the next evaluation layer.</p>
      <ul class="topic-tags" aria-label="Research topics"><li>Video retrieval</li><li>CLIP embeddings</li><li>Spatio-temporal queries</li></ul>
      <a class="home-link" href="{{ '/portfolio/video-querying/' | relative_url }}">Architecture and validation ↗</a>
    </article>
    <article class="work-card">
      <div class="card-topline"><span>Industry / Zoox</span><span>May — Aug 2026</span></div>
      <h3>Evaluating an agentic knowledge base against real tasks.</h3>
      <p class="card-role">Agentic AI Intern · Foster City, CA</p>
      <p>I developed an agentic knowledge-base framework for CAD workflows, document retrieval, and LLM tool calling into SAP systems.</p>
      <p>On an 84-question benchmark, fully correct and source-grounded responses improved from 50/84 (59.5%) to 62/84 (73.8%) across five evaluation dimensions.</p>
      <ul class="topic-tags" aria-label="Internship topics"><li>Agent evaluation</li><li>RAG</li><li>LoRA / QLoRA</li></ul>
    </article>
  </div>
</section>

<section class="home-section" aria-labelledby="experience-title">
  <div class="section-heading"><div><p class="eyebrow">02 / Selected experience</p><h2 id="experience-title">Methods that survive real operating constraints.</h2></div></div>
  <div class="interest-grid">
    <article><span class="interest-number">01</span><h3>American Express</h3><p>Built RAG and agentic-assistant prototypes; contributed model evaluation and governance workflows supporting 290+ teams and reducing validation turnaround by 30%.</p></article>
    <article><span class="interest-number">02</span><h3>Data valuation at scale</h3><p>Implemented CUDA-accelerated Data Shapley workflows for more than one million samples, reducing compute cost by 50% while keeping the question focused on training-data value—not feature attribution.</p></article>
    <article><span class="interest-number">03</span><h3>Truminds</h3><p>Built telemetry and low-latency inference workflows over more than 1 TB/day; reduced a server-event diagnosis workflow from minutes to under two seconds.</p></article>
  </div>
</section>

<section class="home-section" aria-labelledby="papers-title">
  <div class="section-heading"><div><p class="eyebrow">03 / Selected publications</p><h2 id="papers-title">Research with methods and evidence.</h2></div><a class="home-link" href="{{ '/publications/' | relative_url }}">All publications ↗</a></div>
  {% for paper in site.publications reversed %}
  <article class="paper-row"><span class="paper-year">{{ paper.date | date: '%Y' }}</span><div><p class="paper-venue">{{ paper.venue }}</p><h3><a href="{{ paper.link }}">{{ paper.title }} <span aria-hidden="true">↗</span></a></h3><p class="paper-authors">{{ paper.authors }}</p></div></article>
  {% endfor %}
</section>

<section class="home-section background-grid" aria-labelledby="background-title">
  <div>
    <p class="eyebrow">04 / Academic background</p>
    <h2 id="background-title">A quantitative foundation for applied ML.</h2>
    <p>My work spans generative AI evaluation, retrieval, scalable data valuation, and interpretable ML. I prefer explicit evaluation protocols and scope statements over polished but untestable system claims.</p>
    <a class="home-link" href="{{ '/files/Subhajit_Bag_Resume_oct26.pdf' | relative_url }}" download>Download the academic CV ↗</a>
  </div>
  <div class="education-card">
    <h3>Education</h3>
    <p><strong>Georgia Institute of Technology</strong><br>M.S. in Computer Science · Aug 2025–May 2027<br><span>GPA: 4.0 / 4.0</span></p>
    <p><strong>Indian Institute of Technology Kharagpur</strong><br>B.Tech. in Chemical Engineering · Jun 2019–May 2023<br><span>Minor: Mathematics and Computing · CGPA: 8.83 / 10</span></p>
  </div>
</section>

<section class="home-closing" aria-labelledby="contact-title">
  <p class="eyebrow">Let’s compare notes</p>
  <h2 id="contact-title">Interested in reliable ML systems?</h2>
  <p>I welcome conversations about retrieval evaluation, multimodal systems, and practical methods for making model outputs easier to inspect.</p>
  <a class="home-link" href="mailto:{{ site.author.email }}">Get in touch ↗</a>
</section>
