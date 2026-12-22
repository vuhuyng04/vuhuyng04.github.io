---
layout: page
permalink: /academic-programs/
title: Programs & Certificates
description: Training programs and professional certifications.
nav: true
nav_order: 3
---

{%- comment -%}
Same entry layout as /awards/ (the entry styles in assets/css/main.scss),
followed by a compact certificate list.

PDFs, linked rather than embedded (embedded viewers render as empty boxes on
iOS and in many in-app browsers):

1. assets/pdf/aio2024.pdf — the AI VIET NAM AIO2024 module certificates.
2. assets/pdf/certificates.pdf — the online certificates, merged from the
   individual PDFs in assets/pdf/academic/ by bin/merge_certificates.py, with
   a bookmark per certificate.

Adding a certificate: drop the PDF into assets/pdf/academic/ named
"5_Its Title.pdf", rerun bin/merge_certificates.py, add a <li> below, and
commit. Keep assets/json/resume.json in sync so the Resume lists it too.

Every PDF URL carries ?v=<mtime>: the paths never change when a file is
rebuilt, and browsers hold on to the old bytes without it. Compute the stamp on
its own line: chaining `| date` after `| append` applies it to the whole
string, which Liquid parses as a date, collapsing the URL to an epoch number.

TWO THINGS THIS FILE HAS TO GET RIGHT, both of which fail silently:

1. Emit headings as HTML <h2>, not Markdown `##`. Liquid's trimming tags
   (`-%}`) swallow the blank line a Markdown heading needs to open a block.
2. Keep every emitted line flush at column 0. Markdown reads four leading
   spaces as a code block, so indenting this HTML publishes it as escaped
   source inside <pre><code>.
   {%- endcomment -%}

{%- assign aio = nil -%}
{%- assign merged = nil -%}
{%- for f in site.static_files -%}
{%- if f.path == '/assets/pdf/aio2024.pdf' -%}{%- assign aio = f -%}{%- endif -%}
{%- if f.path == '/assets/pdf/certificates.pdf' -%}{%- assign merged = f -%}{%- endif -%}
{%- endfor -%}
{%- if aio -%}
{%- assign aio_v = aio.modified_time | date: '%s' -%}
{%- assign aio_url = aio.path | relative_url | append: '?v=' | append: aio_v -%}
{%- endif -%}
{%- if merged -%}
{%- assign merged_v = merged.modified_time | date: '%s' -%}
{%- assign merged_url = merged.path | relative_url | append: '?v=' | append: merged_v -%}
{%- endif -%}

<h2 id="programs" class="entry-section">Training programs</h2>
<div class="entry-list">
<article class="entry">
<div class="entry-date"><span class="entry-year">2026</span><span class="entry-month">Sep–Dec</span></div>
<div class="entry-body">
<span class="entry-type">Applied AI program · Advanced track</span>
<h3 class="entry-title">AI in Action (AI20k), Cohort IV</h3>
<p class="entry-org">VinUniversity × Vingroup · Hanoi, Vietnam</p>
<p class="entry-desc">Completed the advanced track (Levels 3–4) of Vingroup's 20,000 Applied AI Talent Program, an SFIA-aligned program in three stages: foundational AI skills, simulation-based training, and enterprise implementation on AI projects at Vingroup companies.</p>
<p class="entry-desc">Built agentic AI systems with multi-agent orchestration (LangGraph), tool integration over the Model Context Protocol, agent-to-agent communication, retrieval-augmented generation, and LLM evaluation and guardrails, deployed with LLMOps and observability practices.</p>
<p class="entry-links"><a href="https://vinuni.edu.vn/aithucchien/" target="_blank" rel="noopener">Program</a></p>
<div class="entry-figure">
{% include figure.liquid loading="lazy" path="assets/img/programs/vinuni-vingroup-ai20k-completion.jpg" class="img-fluid rounded z-depth-1" zoomable=true alt="VinUni and Vingroup AI20k completion certificate" %}
</div>
</div>
</article>
<article class="entry">
<div class="entry-date"><span class="entry-year">2025</span><span class="entry-month">Jun</span></div>
<div class="entry-body">
<span class="entry-type">Residency program</span>
<h3 class="entry-title">AI VIET NAM — AIO2024 Residency</h3>
<p class="entry-org">AI VIET NAM · June 2024 – June 2025</p>
<p class="entry-desc">One-year residency of 300+ sessions covering mathematics for AI, machine learning, deep learning, computer vision, NLP, and generative AI and LLMs. Passed the final examinations of all four modules and graduated on 22 June 2025. Member of the AI VIET NAM Research Group, co-authoring peer-reviewed papers in machine translation and object detection.</p>
<dl class="entry-facts">
<dt>Modules</dt>
<dd>Machine Learning · Deep Learning · Computer Vision and NLP · GenAI and LLMs</dd>
</dl>
<p class="entry-links"><a href="https://lms.aivietnam.edu.vn/verification/accomplishments/72751297" target="_blank" rel="noopener">Verify</a>{% if aio %}<a href="{{ aio_url }}" target="_blank" rel="noopener">Certificates (PDF)</a>{% endif %}</p>
<div class="entry-figure">
{% include figure.liquid loading="lazy" path="assets/img/programs/ai-viet-nam-aio2024-graduation.jpg" class="img-fluid rounded z-depth-1" zoomable=true alt="AI VIET NAM AIO2024 certificate of graduation for the GenAI and LLMs module" %}
</div>
</div>
</article>
</div>

<h2 id="certificates" class="entry-section">Professional certificates</h2>
<ul class="cert-list">
<li><span class="cert-year">2026</span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/certificate/94DCDN7C1M23" target="_blank" rel="noopener">Getting Started with Data Analytics on AWS</a><span class="cert-issuer">Amazon Web Services</span></span></li>
<li><span class="cert-year">2026</span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/certificate/B7HR2XBHBL88" target="_blank" rel="noopener">Machine Learning Operations (MLOps): Getting Started</a><span class="cert-issuer">Google Cloud</span></span></li>
<li><span class="cert-year">2026</span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/professional-cert/8XIWN5631DMR" target="_blank" rel="noopener">IBM Data Science Professional Certificate</a><span class="cert-issuer">IBM Skills Network</span></span></li>
<li><span class="cert-year">2025</span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/specialization/LO035J80BA7R" target="_blank" rel="noopener">Deep Learning Specialization</a><span class="cert-issuer">DeepLearning.AI</span></span></li>
<li><span class="cert-year"></span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/certificate/7WE5MQ21FY8I" target="_blank" rel="noopener">AWS Cloud Practitioner Essentials</a><span class="cert-issuer">Coursera</span></span></li>
<li><span class="cert-year"></span><span class="cert-body"><a href="https://www.coursera.org/account/accomplishments/specialization/O7766J56J2YB" target="_blank" rel="noopener">Project Management Principles and Practices</a><span class="cert-issuer">Coursera</span></span></li>
</ul>
{%- if merged -%}
<p class="entry-links"><a href="{{ merged_url }}" target="_blank" rel="noopener">All certificates (PDF)</a></p>
{%- endif -%}
<p class="cert-note">Each title links to its verification page on Coursera.</p>
