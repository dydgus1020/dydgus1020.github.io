---
layout: archive
title: "Research Funding"
permalink: /funding/
author_profile: true
---

{% comment %}Funding records live in _data/cv.yml and are shared with the CV page and the PDF CV.{% endcomment %}
{% assign groups = "ongoing:Ongoing,completed:Completed" | split: "," %}
{% for g in groups %}
{% assign key = g | split: ":" | first %}
{% assign items = site.data.cv.funding | where: "status", key %}
{% if items.size > 0 %}
## {{ g | split: ":" | last }}

{% for f in items %}
### {{ f.title }}

- **Role:** {{ f.role }}
- **Funding program:** {{ f.program }}
- **Funding agency:** {{ f.agency }}
- **Project period:** {{ f.period }}
- **Grant No.:** {{ f.grant_no }}
{% endfor %}
{% endif %}
{% endfor %}
