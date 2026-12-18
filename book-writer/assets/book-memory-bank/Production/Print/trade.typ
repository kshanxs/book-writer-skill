// Trade book interior: novels, memoir, narrative and general non-fiction, poetry.
// `book.py export pdf` builds the book with this file. It can also be used directly:
//   #import "trade.typ": *
//   #show: book.with(title: "Title", author: "Author")
//   = Chapter One
// Tested with Typst 0.15. See references/print_layout.md in the book-writer skill.

// Libertinus Serif ships with Typst, so the book builds anywhere. For a classic look pass an
// installed book face, for example font: ("EB Garamond", "Libertinus Serif").
#let serif = ("Libertinus Serif",)

// Plain text of a heading, for the page-fill checker.
#let plain(it) = {
  if type(it) == str { it }
  else if it.has("text") { it.text }
  else if it.has("children") { it.children.map(plain).join("") }
  else if it.has("body") { plain(it.body) }
  else if it == [ ] { " " }
  else { "" }
}

// Excludes the current page from the page-fill check.
#let nofill() = context [#metadata(here().page())<bw-nofill>]

// A scene break. A visible ornament, so the break is never lost at the top or bottom of a page.
// Defined here so Markdown scene breaks (---) converted by Pandoc work on any Typst version.
#let divider() = block(width: 100%, above: 1.1em, below: 1.1em, sticky: true,
  align(center, text(tracking: .6em)[\*\*\*]))

// True on pages before the first chapter opens.
#let in-front(page) = query(heading.where(level: 1)).all(h => h.location().page() > page)

#let book(
  title: "Untitled",
  subtitle: none,
  author: "",
  trim: (5.5in, 8.5in),          // width, height. 6x9in for most non-fiction.
  // Inside margin grows with page count. 0.75in covers print-on-demand minimums up to about 700 pages.
  margin: (inside: 0.75in, outside: 0.6in, top: 0.75in, bottom: 0.7in),
  bleed: none,                    // for art that runs off the page: (outside: 0.125in, y: 0.125in)
  chapter-start: "any",           // "any" or "recto" (right-hand page); the first chapter is always recto
  heads: "author-title",          // verso/recto running heads: "author-title", "title-chapter" or none
  font: serif,
  size: 11pt,
  leading: .62em,                 // about 135% line spacing
  justify: true,                  // false (ragged right) for early readers and chapter books
  copyright: auto,                // text for the copyright page; none to leave it out
  dedication: none,
  contents: false,                // a contents page; usual for non-fiction, rare for novels
  body,
) = {
  set document(title: title, author: author)
  let page-args = (width: trim.at(0), height: trim.at(1), binding: left, margin: margin)
  if bleed != none { page-args.insert("bleed", bleed) }
  let opener(page) = query(heading.where(level: 1)).any(h => h.location().page() == page)
  set page(..page-args,
    header: context {
      let page = here().page()
      if in-front(page) or opener(page) or heads == none { return none }
      let previous = query(selector(heading.where(level: 1)).before(here()))
      let chapter = if previous.len() > 0 { previous.last().body } else { [] }
      set text(size: .8em, tracking: .08em)
      if calc.even(page) {
        align(center, smallcaps(if heads == "author-title" { author } else { title }))
      } else {
        align(center, smallcaps(if heads == "author-title" { title } else { chapter }))
      }
    },
    footer: context {
      if in-front(here().page()) { return none }
      set text(size: .85em)
      align(center, counter(page).display("1"))
    })
  // Blank pages left by a recto chapter start carry no running head or folio.
  show pagebreak.where(to: "odd"): set page(header: none, footer: none)
  set text(font: font, size: size, lang: "en", hyphenate: auto,
    costs: (widow: 100%, orphan: 100%, runt: 100%))
  set par(justify: justify, leading: leading, spacing: leading,
    first-line-indent: (amount: 1.2em, all: false))
  show heading: it => {
    if it.level == 1 {
      // The first chapter starts the main matter on a recto page, numbered 1.
      context {
        let first = query(heading.where(level: 1)).first().location() == it.location()
        pagebreak(to: if first or chapter-start == "recto" { "odd" } else { none }, weak: true)
        if first { counter(page).update(1) }
      }
      context [#metadata((page: here().page(), level: 1, title: plain(it.body), profile: "trade",
        height: page.height / 1pt, top: margin.top / 1pt, bottom: margin.bottom / 1pt))<bw-topic>]
      v(trim.at(1) * .18)   // chapter sink
      block(width: 100%, below: 2.2em, sticky: true,
        align(center, text(size: 1.6em, weight: "regular", it.body)))
    } else {
      block(above: 1.6em, below: .9em, sticky: true, text(size: 1.05em, weight: "bold", it.body))
    }
  }
  show figure.caption: set text(size: .85em)

  // Title page.
  page(header: none, footer: none)[
    #nofill()
    #v(trim.at(1) * .22)
    #align(center)[
      #text(size: 2.2em, title)
      #if subtitle != none { v(.6em); text(size: 1.2em, style: "italic", subtitle) }
      #v(2.5em)
      #text(size: 1.2em, smallcaps(author))
    ]
  ]
  // Copyright page on the back of the title page.
  page(header: none, footer: none)[
    #nofill()
    #set text(size: .8em)
    #set par(justify: false, first-line-indent: 0pt)
    #align(bottom, if copyright == auto [Copyright © #datetime.today().year() #author. All rights reserved.]
      else if copyright != none { copyright })
  ]
  if dedication != none {
    page(header: none, footer: none)[
      #nofill()
      #v(trim.at(1) * .25)
      #align(center, emph(dedication))
    ]
  }
  if contents {
    pagebreak(to: "odd", weak: true)
    nofill()
    align(center, text(size: 1.4em)[Contents])
    v(1.5em)
    outline(title: none, depth: 1)
  }
  body
}
