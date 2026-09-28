---
layout: archive
title: "Sitemap"
permalink: /sitemap/
author_profile: true
---

{% include base_path %}

A list of the public academic content on this site. An [XML version]({{ base_path }}/sitemap.xml) is also available for search engines.

<h2>Pages</h2>
<ul>
  <li><a href="{{ base_path }}/">About Me</a></li>
  <li><a href="{{ base_path }}/research/">Research</a></li>
  <li><a href="{{ base_path }}/publications/">Publications</a></li>
  <li><a href="{{ base_path }}/funding/">Research Funding</a></li>
  <li><a href="{{ base_path }}/talks/">Talks</a></li>
  <li><a href="{{ base_path }}/teaching/">Teaching</a></li>
  <li><a href="{{ base_path }}/cv/">CV</a></li>
</ul>

<h2>Publications</h2>
{% assign publications = site.publications | sort: "date" | reverse %}
{% for post in publications %}
  {% include archive-single.html %}
{% endfor %}

<h2>Talks</h2>
{% assign talks = site.talks | sort: "date" | reverse %}
{% for post in talks %}
  {% include archive-single-talk.html %}
{% endfor %}

<h2>Teaching</h2>
{% assign teaching = site.teaching | sort: "date" | reverse %}
{% for post in teaching %}
  {% include archive-single.html %}
{% endfor %}
