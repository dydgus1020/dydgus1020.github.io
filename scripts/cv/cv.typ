// Academic CV template. Data comes from _data/cv.yml and
// scripts/cv/build/collections.json (written by build_cv.py).

#let cv = yaml("/_data/cv.yml")
#let col = json("build/collections.json")
#let private = if sys.inputs.at("private", default: none) != none {
  yaml("build/private.yml")
} else { (:) }
#let m(s) = eval(s, mode: "markup")

#let accent = rgb("#1f3a5f")
#let muted = rgb("#555555")

#set document(title: col.author.name + " – Curriculum Vitae", author: col.author.name)
#set page(
  paper: "a4",
  margin: (x: 2.2cm, top: 2.2cm, bottom: 2.2cm),
  footer: context [
    #set text(8pt, fill: muted)
    #col.author.name — Curriculum Vitae #h(1fr) Updated #col.updated #h(1fr) #counter(page).display("1 / 1", both: true)
  ],
)
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#set par(justify: false, leading: 0.78em)
#show link: set text(fill: accent)
#set list(spacing: 0.9em, indent: 0.3em)

#let section(title) = {
  v(1.6em)
  block(below: 0.9em, sticky: true)[
    #text(12pt, weight: "semibold", fill: accent, smallcaps(title))
    #v(-0.5em)
    #line(length: 100%, stroke: 0.6pt + accent)
  ]
}

// Entry with a right-aligned date column.
#let entry(date, body) = block(below: 1.05em, breakable: false, grid(
  columns: (1fr, auto),
  column-gutter: 1em,
  body,
  align(right, text(fill: muted, date)),
))

#let sub(body) = text(fill: muted, body)

// ---------- Header ----------
#align(center)[
  #text(22pt, weight: "semibold", fill: accent, col.author.name)
  #v(-0.3em)
  #text(11pt)[#cv.position · #cv.affiliation]
  #v(-0.4em)
  #text(9.5pt, fill: muted)[
    #cv.location ·
    #link("mailto:" + col.author.email)[#col.author.email]
    #if "phone" in private [ · #private.phone ]
    · #link(cv.website)[#cv.website.replace("https://", "")]
    · #link(col.author.googlescholar)[Google Scholar]
  ]
]

// ---------- Sections ----------
#section("Research Interests")
#for r in cv.research_interests [
  - *#r.area:* #r.topics
]

#section("Academic Positions")
#for c in cv.career {
  entry(c.period)[*#c.title* \ #sub[#c.organization, #c.location]]
}

#section("Education")
#for e in cv.education {
  entry(e.period)[
    *#e.degree*, #e.institution \
    #sub[#e.department, #e.location]
    #if "thesis" in e [ \ Thesis: #link(e.thesis_url, emph(e.thesis))]
    \ #sub[Adviser#if e.advisers.contains(" and ") [s]: #e.advisers.replace("Prof. ", "") · GPA #e.gpa]
  ]
}

#section("Research Funding")
#for f in cv.funding {
  entry(f.period)[
    *#f.title* \
    #sub[#f.role · #f.program, #f.agency · Grant No. #f.grant_no]
  ]
}

#section("Publications")
#let pubs = col.published
#text(10.5pt, weight: "semibold")[Published Journal Articles]
#v(0.45em)
#{
  set enum(numbering: n => "[J" + str(pubs.len() - n + 1) + "]", body-indent: 0.6em, spacing: 1.15em)
  enum(..pubs.map(p => m(p.citation)))
}

#if col.submitted.len() > 0 {
  v(0.9em)
  text(10.5pt, weight: "semibold")[Submitted / Under Review]
  v(0.45em)
  let s = col.submitted
  set enum(numbering: n => "[S" + str(s.len() - n + 1) + "]", body-indent: 0.6em, spacing: 1.15em)
  enum(..s.map(p => m(p.citation)))
}

#section("Talks")
#for t in col.talks {
  entry(t.date)[#m(t.title) \ #sub[#m(t.venue), #m(t.location)]]
}

#section("Teaching")
#for t in col.teaching {
  entry(m(t.period))[*#m(t.title)* \ #sub[#m(t.duties)]]
}

#section("Advisory Activities")
#for a in cv.advisory {
  entry(a.period)[
    *#a.role*, #a.activity \
    #sub[#a.organization] \
    #sub[#a.detail]
  ]
}

#section("Computer Skills")
#cv.computer_skills
