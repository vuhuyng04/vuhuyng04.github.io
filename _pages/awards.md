---
layout: page
permalink: /awards/
title: "Awards & Scholarships"
description: Research awards, scholarships and competitive funding.
nav: true
nav_order: 2
---

<!--
  Hand-written HTML on purpose. The awards array in assets/json/resume.json is
  read by the CV gem directly, not exposed as site.data, so a Liquid loop over it
  would render nothing without any error. Add entries by hand below, newest
  first, and keep assets/json/resume.json in sync so the Resume page lists the
  same awards. Styles live in assets/css/main.scss under "/awards/".
-->

<div class="award-list">
  <article class="award-entry">
    <div class="award-date">
      <span class="award-year">2026</span>
      <span class="award-month">Dec</span>
    </div>
    <div class="award-body">
      <span class="award-type">Scholarship</span>
      <h3 class="award-title">FPT Future Tech Talents 2026 Scholarship</h3>
      <p class="award-org">Quantum AI &amp; Cyber Security Institute (QACI) · FPT Corporation</p>
      <p class="award-desc">
        Scholarship for a three-month internship in QACI's specialist lab, working under expert guidance. The programme spans
        artificial intelligence, cyber security and quantum technology.
      </p>
      <dl class="award-facts">
        <dt>Selection</dt>
        <dd>One of four students selected at FPT University, Can Tho campus (Artificial Intelligence major)</dd>
        <dt>Value</dt>
        <dd>VND 30,000,000</dd>
        <dt>Duration</dt>
        <dd>Three-month internship at QACI</dd>
      </dl>
      <p class="award-links">
        <a href="https://cantho.fpt.edu.vn/hoc-bong-fpt-future-tech-talents-2026/" target="_blank" rel="noopener">Announcement</a>
      </p>
    </div>
  </article>

  <article class="award-entry">
    <div class="award-date">
      <span class="award-year">2026</span>
      <span class="award-month">Nov</span>
    </div>
    <div class="award-body">
      <span class="award-type">Research award</span>
      <h3 class="award-title">Best Paper Award</h3>
      <p class="award-org">
        EAI FISAT 2026 · EAI–FPT International Conference on Intelligent Systems and Advanced Technologies, 25–26 November 2026
      </p>
      <p class="award-paper">Multi-View Representation Learning and Cross-View Interaction Modeling for Semantic Candidate–Job Matching</p>
      <p class="award-authors">The Anh Le, Phong Huan Thai, <em>Vu Huy Nguyen</em>, Hoang Kiet Dang, and Thi Bich Tuyen Nguyen</p>
      <p class="award-links">
        <a href="https://fisat.eai-conferences.org/2026/" target="_blank" rel="noopener">Conference</a>
      </p>
      <div class="award-figure">
        {% include figure.liquid loading="lazy" path="assets/img/awards/fisat-2026-best-paper.jpg" class="img-fluid rounded z-depth-1" zoomable=true alt="Best Paper Award certificate from EAI FISAT 2026" %}
      </div>
    </div>
  </article>
</div>
