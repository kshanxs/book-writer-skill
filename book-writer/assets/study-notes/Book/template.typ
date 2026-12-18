// Print template for study guides and exam notes. Tested with Typst 0.15.
// Rules it enforces: every level-2 topic starts at the top of a page, a unit title
// shares its page with its first topic, figures stay where they are written (no
// floats), questions keep their answers, and page numbers come from labels.
// See references/print_layout.md in the book-writer skill.

// Palette. Change these to restyle the whole book.
#let accent = rgb("104c43")   // headings, table header rows
#let ink = rgb("203337")      // body text
#let link-color = rgb("006c69")
#let warm = rgb("994729")     // question boxes, figure labels
#let cream = rgb("fcf2dc")    // question box fill
#let mint = rgb("e8f4ef")     // callouts, alternate table rows
#let serif = ("Charter", "Georgia", "Libertinus Serif")
#let sans = ("Avenir Next", "Helvetica Neue", "Arial", "Libertinus Serif")
#let small(body) = text(font: sans, size: 8pt, weight: "semibold", tracking: .7pt, body)

// Plain text of a heading, for the page-fill checker.
#let plain(it) = {
  if type(it) == str { it }
  else if it.has("text") { it.text }
  else if it.has("children") { it.children.map(plain).join("") }
  else if it.has("body") { plain(it.body) }
  else if it == [ ] { " " }
  else { "" }
}

// Mark the current page as exempt from the page-fill check (cover, contents).
// Use it in the text only when a short page is the right result, and say why.
#let nofill() = context [#metadata(here().page())<bw-nofill>]

#let just-unit = state("bw-just-unit", false)

#let book(
  title: "Exam Notes",
  author: "",
  header: [],             // left of the running header, for example the course name
  footer: [],             // left of the footer
  paper: "a4",
  margin: (x: 17mm, top: 19mm, bottom: 17mm),
  body,
) = {
  set document(title: title, author: author)
  set page(paper: paper, margin: margin,
    header: context if counter(page).get().first() > 1 {
      let heads = query(heading.where(level: 1)).filter(h => h.location().page() <= here().page())
      set text(fill: accent, font: sans, size: 8pt)
      small(upper(header))
      h(1fr)
      if heads.len() > 0 { heads.last().body }
      v(3pt)
      line(length: 100%, stroke: .6pt + accent.lighten(60%))
    },
    footer: context if counter(page).get().first() > 1 {
      set text(font: sans, size: 8pt, fill: accent)
      footer
      h(1fr)
      if query(<contents>).len() > 0 { link(<contents>)[Contents] }
      h(10pt)
      if query(<pyq-index>).len() > 0 { link(<pyq-index>)[Past questions] }
      h(1fr)
      text(weight: "bold", size: 10pt, counter(page).display("1"))
    })
  set text(font: serif, size: 10.5pt, fill: ink, lang: "en")
  set par(leading: .55em, spacing: .75em, justify: true)
  set list(indent: .25em, body-indent: .6em, marker: text(fill: link-color)[•], spacing: .45em)
  set enum(spacing: .45em, indent: .2em)
  show strong: set text(fill: accent)
  show link: set text(fill: link-color)
  show heading: it => {
    let n = it.level
    if n == 1 { pagebreak(weak: true) }
    if n == 2 { context if not just-unit.get() { pagebreak(weak: true) } }
    just-unit.update(n == 1)
    if n <= 2 {
      // Page geometry travels with each marker so the checker needs no settings.
      context [#metadata((page: here().page(), level: n, title: plain(it.body), profile: "notes",
        height: page.height / 1pt, top: margin.top / 1pt, bottom: margin.bottom / 1pt))<bw-topic>]
    }
    block(sticky: true, width: 100%, above: if n <= 2 { 0pt } else { 16pt }, below: 8pt)[
      #set par(leading: .3em, justify: false)
      #if n == 1 {
        line(length: 17mm, stroke: 2.4pt + warm)
        v(4pt)
        text(size: 24pt, weight: "bold", fill: accent, it.body)
      } else if n == 2 {
        line(length: 100%, stroke: .7pt + accent.lighten(50%))
        v(4pt)
        text(font: sans, size: 15pt, weight: "bold", fill: accent, it.body)
      } else {
        text(font: sans, size: 11pt, weight: "bold", fill: link-color, it.body)
      }
    ]
  }
  // Tables: header row in the accent colour, repeated on every page; text left-aligned.
  set table(stroke: none, inset: (x: 5pt, y: 4pt),
    fill: (x, y) => if y == 0 { accent } else if calc.even(y) { mint } else { white.darken(2%) })
  show table.cell: set par(justify: false, leading: .4em)
  show table.cell: set text(font: sans, size: 8.8pt)
  show table.cell.where(y: 0): set text(fill: white, weight: "bold")
  body
}

#let cover(title: "Exam Notes", subtitle: none, top-line: none, bottom-line: none) = page(
  margin: 0pt, header: none, footer: none, fill: accent)[
  #nofill()
  #set text(fill: white, font: sans)
  #if top-line != none { place(top + left, dx: 22mm, dy: 24mm, small(upper(top-line))) }
  #place(top + left, dx: 22mm, dy: 39mm, line(length: 166mm, stroke: .8pt + white.transparentize(40%)))
  #place(top + left, dx: 22mm, dy: 58mm)[
    #block(width: 160mm)[
      #set par(leading: 8pt, justify: false)
      #text(font: serif, size: 44pt, title)
      #if subtitle != none { v(9mm); text(size: 14pt, fill: white.transparentize(20%), subtitle) }
    ]
  ]
  #if bottom-line != none { place(bottom + left, dx: 22mm, dy: -24mm, small(upper(bottom-line))) }
]

// Contents in two columns. Page numbers sit in their own right-aligned column.
#let contents(title: "Contents") = {
  pagebreak(weak: true)
  nofill()
  [#text(size: 28pt, fill: accent)[#title]<contents>]
  v(8pt)
  context {
    let entries = query(heading).filter(h => h.level <= 2)
    let row(item) = {
      let main = item.level == 1
      let number = counter(page).at(item.location()).first()
      let r = link(item.location(), grid(columns: (1fr, 22pt), align: (left, right + bottom),
        text(fill: ink, weight: if main { "bold" } else { "regular" })[#item.body #box(width: 1fr, repeat[.])],
        [#number]))
      block(width: 100%, inset: (x: 4pt, y: if main { 5pt } else { 1pt }), fill: if main { mint } else { none }, r)
    }
    set text(font: sans, size: 9.8pt)
    set par(leading: .55em, spacing: .5em, justify: false)
    let half = calc.ceil(entries.len() / 2)
    // Break the columns at a unit title where possible.
    let cut = entries.enumerate().find(((i, h)) => i >= half and h.level == 1)
    let cut = if cut == none { half } else { cut.first() }
    grid(columns: (1fr, 1fr), gutter: 9mm,
      stack(spacing: 2pt, ..entries.slice(0, cut).map(row)),
      stack(spacing: 2pt, ..entries.slice(cut).map(row)))
  }
  nofill()
}

// A question and its answer. The box never splits and never leaves its answer.
// `marks` is a string ("7", "1"), `source` says where the question is from.
#let q(marks, source, body) = block(width: 100%, sticky: true, breakable: false, above: 14pt, below: 7pt,
  fill: cream, inset: (x: 10pt, y: 7pt), stroke: (left: 2.5pt + warm), radius: (right: 4pt))[
  #set par(justify: false)
  #grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
    text(fill: warm, small[QUESTION]),
    text(fill: warm, small[#upper(source)  ·  #marks MARK#if marks != "1" [S]]))
  #v(2pt)
  #text(weight: "bold", size: 11pt, body)
]
#let ans = block(sticky: true, above: 4pt, below: 5pt, text(fill: link-color, small[ANSWER]))

#let figure-count = counter("bw-figure")
#let caption-text(caption) = text(font: sans, size: 8.5pt)[
  #figure-count.step()
  #text(fill: warm, weight: "bold")[Figure #context figure-count.display().] #caption]

// A figure placed exactly where it is written, right after the point it illustrates.
// Shrink `width` a little to save a line; never float it away from its answer.
#let fig(path, caption, width: 80%) = block(width: 100%, breakable: false, above: 10pt, below: 10pt)[
  #align(center)[
    #image(path, width: width)
    #v(2pt)
    #caption-text(caption)
  ]
]

// Text beside its figure, for a short description that belongs to one drawing.
#let beside(body, path, caption, ratio: 55%) = block(breakable: false, above: 10pt, below: 10pt,
  grid(columns: (ratio, 1fr), gutter: 6mm, align: horizon, body,
    align(center)[#image(path, width: 100%)#v(2pt)#caption-text(caption)]))

// One callout style for tips, memory tricks and warnings.
#let callout(title, body) = block(width: 100%, fill: mint, inset: (x: 10pt, y: 8pt),
  stroke: (left: 2.5pt + link-color), radius: (right: 4pt), above: 12pt, below: 10pt)[
  #set par(justify: false)
  #set text(size: 9.8pt)
  #if title != none [#text(fill: link-color, small(upper(title)))\ #v(1pt)]
  #body
]
#let tip(body) = callout("Exam tip", body)
#let trick(body) = callout("Memory trick", body)

// Two cards side by side. Grid cells in one row share a height, so the cards match.
#let cards(left-title, left, right-title, right) = block(width: 100%, breakable: false, above: 12pt, below: 10pt,
  grid(columns: (1fr, 1fr), gutter: 6pt, inset: (x: 10pt, y: 8pt), fill: (cream, mint),
    [#text(fill: warm, small(upper(left-title)))\ #v(1pt) #left],
    [#text(fill: link-color, small(upper(right-title)))\ #v(1pt) #right]))

// A one-mark question with its answer on the next line.
#let one(question, answer) = block(breakable: false, above: 7pt, below: 7pt)[
  #set par(justify: false)
  #text(fill: warm, weight: "bold")[Q.] #text(weight: "bold")[#question]\
  #text(fill: link-color, weight: "bold")[A.] #answer
]

// The printed page number of a label, as a link. Shows "–" when the label is missing,
// which the build check reports, so a stale index never prints a wrong number.
#let pg(target) = context {
  let found = query(target)
  if found.len() == 0 { [–] } else {
    let loc = found.first().location()
    link(loc, text(weight: "bold", fill: accent, str(counter(page).at(loc).first())))
  }
}
