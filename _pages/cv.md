---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% assign cv = site.data.cv %}
<p>{{ site.author.name }}<br>
{{ cv.position }}<br>
{{ cv.affiliation }}<br>
{{ cv.location }}</p>

[Download CV (PDF)](/files/Yonghyeon_Jeon_CV.pdf)

Research Interests
======

{% for r in cv.research_interests %}
- **{{ r.area }}:** {{ r.topics }}
{% endfor %}

Career
======

{% for c in cv.career %}
- **{{ c.period }}:** {{ c.title }}, {{ c.organization }}, {{ c.location }}
{% endfor %}

Education
======

{% for e in cv.education %}
- **{{ e.degree }}, {{ e.department }}**, {{ e.institution }}, {{ e.location }}, {{ e.period }}
  - GPA: {{ e.gpa }}
{% if e.thesis %}  - Thesis: [{{ e.thesis }}]({{ e.thesis_url }})
{% endif %}  - Adviser{% if e.advisers contains " and " %}s{% endif %}: {{ e.advisers }}
{% endfor %}

Publications
======

{% assign submitted_pubs = site.publications | where: "category", "submitted" %}
{% if submitted_pubs.size > 0 %}<h3>Published</h3>{% endif %}
<ul>
{% for post in site.publications reversed %}
  {% if post.category == "submitted" %}{% continue %}{% endif %}
  {% include archive-single-cv.html %}
{% endfor %}
</ul>

{% if submitted_pubs.size > 0 %}
<h3>Submitted / Under Review</h3>
<ul>
{% for post in submitted_pubs reversed %}
  {% include archive-single-cv.html %}
{% endfor %}
</ul>
{% endif %}

Talks
======

<ul>
{% for post in site.talks reversed %}
  <li>
    <a href="{{ post.url | relative_url }}">{{ post.title }}</a><br>
    {{ post.venue }}, {{ post.location }} — {{ post.date | date: "%B %Y" }}
  </li>
{% endfor %}
</ul>

Teaching
======

<ul>
{% for post in site.teaching reversed %}
  <li>
    <strong>{{ post.period }}</strong>: <a href="{{ post.url | relative_url }}">{{ post.title }}</a>{% if post.course %} — {{ post.role }}{% endif %}<br>
    Duties: {{ post.duties }}
  </li>
{% endfor %}
</ul>

Advisory Activities
======

{% for a in cv.advisory %}
- **{{ a.period }}:** {{ a.role }}, {{ a.activity }}, {{ a.organization }}
  - {{ a.detail }}
{% endfor %}

Research Funding
======

{% for f in cv.funding %}
- **{{ f.period }}:** {{ f.title }}
  - {{ f.role }}, {{ f.program }}, {{ f.agency }}, Grant No. {{ f.grant_no }}
{% endfor %}

Computer Skills
======

{{ cv.computer_skills }}
