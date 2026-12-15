---
title: Resume
icon: fas fa-file-alt
order: 5
resume_navigation: true
---

<style>
  @media (min-width: 1200px) {
    .resume-page .resume-section-nav-inline { display: none; }
  }
  .resume-section-nav a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 3px;
  }

  h1.dynamic-title {
    margin: 0.2rem 0 0.45rem;
    color: var(--text-muted-color);
    font-size: 0.92rem;
    font-weight: 600;
  }

  .resume-page h2 {
    margin: 2.1rem 0 0.85rem;
    padding: 0 0 0.4rem 0.75rem;
    border-left: 3px solid var(--link-color);
    border-bottom: 1px solid var(--main-border-color);
    font-size: 1.35rem;
    font-weight: 600;
    line-height: 1.25;
  }

  .resume-page h3 {
    font-size: 1.05rem;
    font-weight: 600;
    line-height: 1.35;
  }

  .resume-page .anchor {
    visibility: visible;
    opacity: 0;
  }

  .resume-page h2:hover .anchor,
  .resume-page h3:hover .anchor,
  .resume-page h4:hover .anchor,
  .resume-page h5:hover .anchor,
  .resume-page .anchor:focus-visible {
    opacity: 1;
  }

  .resume-page p,
  .resume-page li,
  .resume-page dd {
    line-height: 1.55;
  }

  .resume-page .resume-hero {
    margin: 0.45rem 0 1.8rem;
    padding: 0.15rem 0 0.2rem 1.1rem;
    border-left: 3px solid var(--link-color);
  }

  .resume-page .resume-hero h2 {
    margin: 0 0 0.35rem;
    padding: 0;
    border: 0;
    color: var(--heading-color);
    font-size: 2.15rem;
    font-weight: 700;
    line-height: 1.1;
  }

  .resume-page .resume-role {
    margin: 0 0 0.3rem;
    color: var(--text-color);
    font-size: 1.05rem;
    font-weight: 600;
  }

  .resume-page .resume-focus {
    margin: 0 0 0.75rem;
    color: var(--text-muted-color);
  }

  .resume-page .resume-links {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem 1rem;
    margin: 0;
    font-size: 0.95rem;
  }

  .resume-page .resume-summary {
    max-width: 70ch;
    margin: 0;
  }

  .resume-page .resume-note {
    margin: -0.2rem 0 0.7rem;
    color: var(--text-muted-color);
    font-size: 0.9rem;
  }

  .resume-page .resume-skills {
    margin: 0;
  }

  .resume-page .resume-skill-row {
    display: grid;
    grid-template-columns: minmax(8.5rem, 0.42fr) minmax(0, 1fr);
    gap: 0.5rem 1rem;
    padding: 0.65rem 0;
    border-bottom: 1px solid var(--main-border-color);
  }

  .resume-page .resume-skill-row:first-child {
    border-top: 1px solid var(--main-border-color);
  }

  .resume-page .resume-skill-row dt {
    color: var(--heading-color);
    font-weight: 600;
  }

  .resume-page .resume-skill-row dd {
    margin: 0;
  }

  .resume-page .resume-project-title {
    margin: 1.25rem 0 0.2rem;
    padding-top: 0.95rem;
    border-top: 1px solid var(--main-border-color);
    font-size: 1.08rem;
  }

  .resume-page .resume-project-first {
    margin-top: 0.65rem;
    padding-top: 0;
    border-top: 0;
  }

  .resume-page .resume-education-title {
    margin: 0.2rem 0 0.25rem;
  }

  .resume-page .resume-project-meta {
    margin: 0.15rem 0 0.55rem;
    color: var(--text-muted-color);
    font-size: 0.9rem;
  }

  .resume-page .resume-project-meta em {
    font-style: normal;
  }

  .resume-page .resume-project-list {
    margin: 0.35rem 0 0.45rem;
    padding-left: 1.2rem;
  }

  .resume-page .resume-project-list li {
    margin: 0.25rem 0;
  }

  .resume-page .resume-project-links {
    margin: 0.25rem 0 0.7rem;
    font-size: 0.92rem;
  }

  .resume-page .resume-inline-certificate {
    margin: 0.65rem 0 1.15rem;
  }

  .resume-page .resume-inline-certificate .col {
    max-width: 440px;
  }

  .resume-page .resume-featured-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.55rem;
  }

  .resume-page .resume-featured-link {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
    padding: 0.65rem 0.75rem;
    color: var(--text-color);
    background: var(--card-bg);
    border: 1px solid var(--main-border-color) !important;
    border-radius: 0.35rem;
    text-decoration: none;
  }

  .resume-page .resume-featured-link strong {
    color: var(--heading-color);
    font-weight: 600;
    line-height: 1.3;
  }

  .resume-page .resume-featured-link span {
    color: var(--text-muted-color);
    font-size: 0.82rem;
    line-height: 1.4;
  }

  .resume-page .resume-featured-link:hover {
    background: var(--sidebar-hover-bg);
    text-decoration: none;
  }

  .resume-page a:focus-visible {
    outline: 2px solid var(--link-color);
    outline-offset: 3px;
  }

  .resume-page .resume-gallery {
    row-gap: 0.75rem;
  }

  .resume-page .resume-gallery .card {
    background: var(--card-bg);
    border-color: var(--main-border-color);
    box-shadow: none;
  }

  .resume-page .resume-gallery .bg-body-tertiary,
  .resume-page .resume-inline-certificate .bg-body-tertiary {
    display: flex;
    min-height: 9rem;
    align-items: center;
    justify-content: center;
    padding: 0.5rem !important;
  }

  .resume-page .resume-gallery .card img,
  .resume-page .resume-inline-certificate .card img {
    display: block;
    width: auto;
    height: 125px !important;
    max-width: 100%;
    object-fit: contain;
  }

  .resume-page .resume-gallery .card-body {
    padding: 0.8rem;
  }

  .resume-page .resume-gallery .card-title {
    font-size: 0.98rem;
    font-weight: 600;
    line-height: 1.3;
  }

  .resume-page .resume-gallery .card-text {
    line-height: 1.45;
  }

  .resume-page .resume-contact {
    margin-bottom: 0;
  }

  @media (max-width: 575.98px) {
    .resume-page h2 {
      margin-top: 1.7rem;
    }

    .resume-page .resume-hero h2 {
      font-size: 1.8rem;
    }

    .resume-page .resume-skill-row,
    .resume-page .resume-featured-grid {
      grid-template-columns: 1fr;
    }

    .resume-page .resume-skill-row {
      gap: 0.1rem;
    }

    .resume-page .resume-inline-certificate .col {
      max-width: 100%;
    }
  }
</style>

{% assign resume = site.data.resume %}
<div class="resume-page" markdown="0">
<header class="resume-hero" aria-labelledby="resume-name">
<h2 id="resume-name">{{ resume.name | escape }}</h2>
<p class="resume-role">{{ resume.title | escape }}</p>
<p class="resume-focus">{{ resume.focus | escape }}</p>
<nav class="resume-links" aria-label="Resume contact and download links">
{% for link in resume.contacts %}
<a href="{{ link.url | escape }}">{{ link.label | escape }}</a>
{% endfor %}
<a href="{{ resume.pdf_path | relative_url }}" download>Download Resume (PDF)</a>
</nav>
</header>

{% include resume-navigation.html location="inline" %}

<h2 id="summary">Summary</h2>
<p class="resume-summary">{{ resume.summary | escape }}</p>

<h2 id="technical-skills">Technical Skills</h2>
<p class="resume-note">Skills reflect coursework, personal practice, and documented lab or project work.</p>
<dl class="resume-skills">
{% for skill in resume.skills %}
<div class="resume-skill-row"><dt>{{ skill.label | escape }}:</dt><dd>{{ skill.description | escape }}</dd></div>
{% endfor %}
</dl>

<h2 id="projects">Selected Technical Projects &amp; Experience</h2>
{% for project in resume.projects %}
<h3 class="resume-project-title{% if forloop.first %} resume-project-first{% endif %}">{{ project.title | escape }}</h3>
<p class="resume-project-meta"><em>{{ project.context | escape }}</em></p>
<ul class="resume-project-list">
{% for bullet in project.bullets %}
<li>{{ bullet | escape }}</li>
{% endfor %}
</ul>
{% if project.links.size > 0 %}
<p class="resume-project-links">
{% for link in project.links %}
{% assign first_char = link.url | slice: 0 %}
{% if first_char == '/' %}{% assign url = link.url | relative_url %}{% else %}{% assign url = link.url %}{% endif %}
<a href="{{ url | escape }}">{{ link.label | escape }}</a>{% unless forloop.last %} | {% endunless %}
{% endfor %}
</p>
{% endif %}
{% endfor %}

<h2 id="education">Education</h2>
<h3 class="resume-education-title">{{ resume.education.institution | escape }}</h3>
<p><strong>{{ resume.education.degree | escape }}</strong><br>{{ resume.education.status | escape }}</p>

<h2 id="ctf-achievements">{{ resume.ctf_achievements.heading | escape }}</h2>
<ul class="resume-project-list">
{% for item in resume.ctf_achievements.items %}
<li><strong>{{ item.title | escape }}:</strong> {{ item.result | escape }} <a href="#credential-{{ item.credential_id }}">Certificate</a>{% if item.verification %} | <a href="{{ item.verification | escape }}">Verify</a>{% endif %}</li>
{% endfor %}
</ul>
<p class="resume-note">{{ resume.ctf_achievements.note | escape }}</p>

<h2 id="credentials">Certifications, Courses &amp; Training</h2>
<h3>Featured Credentials</h3>
<div class="resume-featured-grid">
{% assign featured = resume.credentials | where: "featured", true %}
{% for credential in featured %}
<a class="resume-featured-link" href="#credential-{{ credential.id }}"><strong>{{ credential.title | escape }}</strong><span>{{ credential.issuer | escape }} · {{ credential.classification | escape }}{% if credential.issued %} · {{ credential.issued }}{% endif %}</span></a>
{% endfor %}
</div>

<h3>Complete Credential Archive</h3>
<p class="resume-note">{{ resume.credentials.size }} records total.</p>
{% assign groups = resume.credentials | group_by: "category" %}
{% for group in groups %}
<h4>{{ group.name | escape }}</h4>
<div class="row row-cols-1 row-cols-md-2 g-3 mb-4 resume-gallery">
{% for credential in group.items %}
{% assign image = credential.image | relative_url %}
<div class="col">
<div class="card h-100" id="credential-{{ credential.id }}">
<div class="bg-body-tertiary text-center py-2">
<a href="{{ image }}" class="popup" data-gallery="resume-certificates" target="_blank" rel="noopener noreferrer"><img src="{{ image }}" alt="{{ credential.alt | escape }}" loading="lazy"></a>
</div>
<div class="card-body p-3">
<h5 class="h6 card-title mb-1" data-toc-skip>{{ credential.title | escape }}</h5>
<p class="card-text small text-muted mb-1">{{ credential.issuer | escape }}</p>
<p class="card-text small mb-0"><em>{{ credential.classification | escape }}</em>{% if credential.issued %} · {{ credential.issued | escape }}{% endif %}{% if credential.expires %} · Valid through {{ credential.expires }}{% endif %}{% if credential.verification %} · <a href="{{ credential.verification | escape }}">Verify credential</a>{% endif %}</p>
</div>
</div>
</div>
{% endfor %}
</div>
{% endfor %}

<h2 id="contact">References and Contact</h2>
{% assign email = resume.contacts | where: "label", "Email" | first %}
<p>Email: <a href="{{ email.url | escape }}">{{ email.url | remove_first: "mailto:" | escape }}</a></p>
<p>{{ resume.references | escape }}</p>
</div>
