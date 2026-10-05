---
layout: portfolio-home
permalink: /
title: "Subhajit Bag — Machine Learning & Data Systems"
description: "Georgia Tech CS graduate student researching reliable video queries with Prof. Kexin Rong. Previously a Data Science Intern at Zoox."
author_profile: false
redirect_from:
  - /about/
  - /about.html
---
<section class="home-hero" aria-labelledby="intro-title">
  <div>
    <p class="eyebrow">Machine learning · Perception · Data systems</p>
    <h1 id="intro-title">Hi, I’m <span>Subhajit Bag.</span></h1>
    <p class="hero-statement">Making sense of complex data.<br>Building ML systems we can trust.</p>
    <p class="hero-description">I’m an M.S. in Computer Science student at Georgia Tech, specializing in Computational Perception and Robotics. My work connects machine learning, computer vision, and reliable data systems.</p>
    <div class="home-actions">
      <a class="home-button" href="#current-work">Explore my work <span aria-hidden="true">↗</span></a>
      <a class="home-link" href="mailto:{{ site.author.email }}">Get in touch <span aria-hidden="true">↗</span></a>
    </div>
  </div>
  <figure class="portrait-card">
    <img src="{{ '/images/profile.png' | relative_url }}" alt="Subhajit Bag" width="400" height="440" fetchpriority="high">
    <figcaption><span class="status-dot" aria-hidden="true"></span>Graduate researcher · Georgia Tech</figcaption>
  </figure>
</section>

<div class="affiliation-strip" aria-label="Academic and industry experience"><span>Georgia Tech</span><span>Zoox</span><span>American Express</span><span>IIT Kharagpur</span></div>

<section class="home-section" id="current-work" aria-labelledby="work-title">
  <div class="section-heading"><div><p class="eyebrow">01 / Current focus & recent experience</p><h2 id="work-title">From perception to useful insight.</h2></div><a class="home-link" href="{{ '/cv/' | relative_url }}">Full experience ↗</a></div>
  <div class="work-grid">
    <article class="work-card research-card"><div class="card-topline"><span>Research / D2I Lab</span><span>Aug 2026 — Present</span></div><h3>Querying the visual world.</h3><p class="card-role">Graduate Researcher · Georgia Tech<br>Advised by Prof. Kexin Rong</p><p>I work on robust spatio-temporal querying over perception-derived video data, studying how noisy detections and tracking outputs affect downstream queries.</p><p>My work explores visual embeddings, trajectory representations, and natural-language interfaces for video understanding.</p><ul class="topic-tags" aria-label="Research topics"><li>Video querying</li><li>Computer vision</li><li>Data quality</li></ul><a class="home-link" href="{{ '/portfolio/video-querying/' | relative_url }}">Research overview ↗</a></article>
    <article class="work-card"><div class="card-topline"><span>Industry / Zoox</span><span>May — Aug 2026</span></div><h3>Data science for autonomous mobility.</h3><p class="card-role">Data Science Intern · Zoox</p><p>Worked on data science and ML problems supporting autonomous-vehicle data pipelines, data integrity monitoring, and knowledge-based systems.</p><p>Evaluated and improved an internal knowledge-base agent and contributed tooling for large-scale AV data workflows.</p><ul class="topic-tags" aria-label="Internship topics"><li>Autonomous vehicles</li><li>Data integrity</li><li>Agent evaluation</li></ul></article>
  </div>
</section>

<section class="home-section" aria-labelledby="research-title"><div class="section-heading"><div><p class="eyebrow">02 / Research interests</p><h2 id="research-title">Reliable learning, from the ground up.</h2></div></div><div class="interest-grid"><article><span class="interest-number">01</span><h3>Data-centric AI</h3><p>How data quality, noise, and representations shape downstream model behavior.</p></article><article><span class="interest-number">02</span><h3>Interpretable learning</h3><p>Understanding predictions and building explainable decision support systems.</p></article><article><span class="interest-number">03</span><h3>ML systems & foundations</h3><p>Connecting scalable learning systems with optimization and learning theory.</p></article></div></section>

<section class="home-section" aria-labelledby="papers-title"><div class="section-heading"><div><p class="eyebrow">03 / Selected publications</p><h2 id="papers-title">Research in practice.</h2></div><a class="home-link" href="{{ '/publications/' | relative_url }}">All publications ↗</a></div>
{% for paper in site.publications reversed %}
<article class="paper-row"><span class="paper-year">{{ paper.date | date: '%Y' }}</span><div><p class="paper-venue">{{ paper.venue }}</p><h3><a href="{{ paper.link }}">{{ paper.title }} <span aria-hidden="true">↗</span></a></h3><p class="paper-authors">{{ paper.authors }}</p></div></article>
{% endfor %}
</section>

<section class="home-section background-grid" aria-labelledby="background-title"><div><p class="eyebrow">04 / Background</p><h2 id="background-title">A path through research & industry.</h2><p>Before Georgia Tech, I worked as an Analyst in AI Research at American Express, building an LLM-powered insight generation engine and exploring Data Shapley and model explainability.</p><p>Earlier research at IIM Ahmedabad and IIM Ranchi focused on cybersecurity policy assessment and traffic safety analytics. At Truminds, I built interpretable models for server tunnel-down events.</p><a class="home-link" href="{{ '/cv/' | relative_url }}">View my CV ↗</a></div><div class="education-card"><h3>Education</h3><p><strong>Georgia Institute of Technology</strong><br>M.S. in Computer Science · 2025–2027<br><span>Computational Perception and Robotics</span></p><p><strong>IIT Kharagpur</strong><br>B.Tech in Chemical Engineering · 2019–2023<br><span>Minor in Mathematics</span></p></div></section>
<section class="home-closing" aria-labelledby="beyond-title"><p class="eyebrow">Beyond the screen</p><h2 id="beyond-title">Always learning. Occasionally strumming.</h2><p>Outside research, I play guitar and ukulele, read about philosophy, science, and creativity, and enjoy learning languages and exploring cultures.</p><a class="home-link" href="mailto:{{ site.author.email }}">Let’s connect ↗</a></section>
