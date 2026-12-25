# Print Layout

Read this file when a book will be printed or read as a PDF: a novel or memoir going to a print-on-demand service, illustrated non-fiction, poetry, a picture book, or study notes that readers print and revise from. It covers choosing the page, the rules every book follows, the rules for each genre, the build and check loop, and what printers need. Figure rules are in `illustration_workflow.md`; study-guide content rules are in `study_guide_craft.md`.

## 1. Pick the Route

| Book | Write in | Build with |
|---|---|---|
| Novel, novella, memoir, biography, narrative or general non-fiction, poetry, early readers | Markdown chapters, as usual | `book.py export pdf`, which sets the chapters with `Production/Print/trade.typ` |
| Study guide, exam notes, workbook, revision book | Typst, from `assets/study-notes/` | `typst compile`, then the page-fill check |
| Picture book, cookbook with photo spreads, anything laid out spread by spread | Art and text placed page by page | A design tool, or Typst with one page per spread; not the Markdown route |
| Ebook | Markdown chapters | `book.py export epub` (Section 9) |

```bash
python3 book-memory-bank/Production/Scripts/book.py export pdf --trim 6x9 --recto
```

`export pdf` combines the chapters, converts them with Pandoc, builds the PDF with Typst and reports layout problems page by page. It needs Pandoc and Typst. A Markdown scene break (`---`) becomes a centred ornament.

| Option | Effect |
|---|---|
| `--trim 6x9` | Page size in inches (default 5.5 x 8.5) |
| `--style fiction` | Author and title running heads, no contents page (default) |
| `--style nonfiction` | Book and chapter running heads, a contents page, chapters on right-hand pages |
| `--style early-reader` | Larger type, looser lines, ragged right, no running heads |
| `--recto` | Every chapter starts on a right-hand page |
| `--draft` | Allows open research flags and writes `BOOK_DRAFT.pdf` |

For other settings (fonts, margins, bleed, dedication), use `trade.typ` directly from a Typst file; its options are listed at the top of the file.

Why Typst: one source of truth, page numbers and cross-references from labels, widow and orphan control, and no patching scripts. Pandoc's conversion of plain prose is clean. What breaks is rewriting its output with regular expressions to force a layout; that grows into special cases for individual chapters. When a book needs a layout the Markdown route cannot express, write that book in Typst directly.

## 2. Settle the Page First

Choose the trim size before laying out anything: it sets the page count, the spine width and the print price.

| Book | Common trim sizes (inches) | Notes |
|---|---|---|
| Novel, memoir | 5.5 x 8.5, 5 x 8, 5.25 x 8, 6 x 9 for long books | 5.5 x 8.5 is the safe default |
| General non-fiction | 6 x 9 | 5.5 x 8.5 for short or self-help books |
| Poetry | 5 x 8, 5.5 x 8.5, 6 x 9 | Wide enough for the longest lines |
| Workbook, textbook, study notes | 7 x 10, 8.5 x 11, A4 | Room for tables and figures |
| Early readers, chapter books | 5.5 x 8.5, 6 x 9 | |
| Picture book | 8.5 x 8.5, 8 x 10, 10 x 8, 8.5 x 11 | Art runs to the edge, so it needs bleed |

**Margins.** The inside margin (gutter) grows with page count, because thick books curve into the binding. Amazon KDP's minimums for the inside margin are 0.375 in up to 150 pages, 0.5 in to 300, 0.625 in to 500, 0.75 in to 700 and 0.875 in to 828. Outside, top and bottom minimums are 0.25 in, or 0.375 in when the book has bleed. IngramSpark asks for 0.5 in on every side. Designers usually use more: about 0.6 to 1 in, so thumbs do not cover text. The trade template defaults to 0.75 in inside and 0.6 to 0.75 in elsewhere, which meets both services up to about 700 pages.

**Bleed.** Only when art, tints or rules run off the page: add 0.125 in to the top, bottom and outside edges, never the inside. A 6 x 9 in page becomes 6.125 x 9.25 in. Typst 0.15 sets this with `page(bleed: ...)`; the trade template takes a `bleed:` option.

**Body text.** A book serif (Garamond, Caslon, Minion, Palatino, Baskerville; Libertinus Serif ships with Typst) at 10 to 12 pt, line spacing about 120 to 145% of the size, and 45 to 90 characters per line. Novels and most non-fiction are justified with hyphenation. Paragraphs take a first-line indent of about 1 to 2 em and no space between them, never both. The first paragraph of a chapter, section or scene starts flush left. Children's books set larger type (Section 4).

## 3. Rules for Every Book

1. **Chapters start on a new page.** The first chapter starts on a right-hand (recto) page numbered 1. Later chapters start on any page (common in commercial fiction, to save pages) or always on a recto (common in non-fiction and literary fiction), consistently. A blank left-hand page before a recto start carries no running head or page number.
2. **Front and back matter in the standard order.** Front: half title, title page, copyright page on its back, dedication, epigraph, contents, foreword, preface, acknowledgements (or at the back), introduction. Back: epilogue or afterword, appendices, notes, glossary, bibliography, index, about the author. Fiction often has no contents page; non-fiction always does.
3. **Running heads and page numbers.** Fiction: author on the left page, title on the right. Non-fiction: book title on the left, chapter title on the right. Leave them off chapter openers, blank pages and the display pages at the front.
4. **No stranded lines.** No single first line of a paragraph at the foot of a page, no single last line at the top of the next, no chapter ending with one to three lines on its last page, and no heading or scene break at the foot of a page. Typst prevents the first two by default (`text(costs: (widow: 100%, orphan: 100%))`); the page-fill check finds the others.
5. **Scene breaks are visible.** Use an ornament (three spaced asterisks or a fleuron), not only a blank line, which disappears when it falls at a page break.
6. **Figures stay with the text that refers to them.** Refer to figures by number, not "below". Place each figure at its reference: inline, or at the top or bottom of the same page or the facing page. Never let it drift past the next heading or into another chapter or topic. In study notes, keep it inline inside its answer (Section 4).
7. **Captions below figures, table titles above tables.** Long tables repeat their header row on every page.
8. **One look throughout.** The same chapter-opening style, heading sizes, callout style and colour meanings in every chapter.
9. **The page budget is a ceiling.** When the author names a size or a print price, stay within it, and say so early if the content needs more.

## 4. Rules by Genre

**Novels and memoir.** Chapter openers sink about a fifth to a third of the page, with the chapter number or title in a consistent style and an optional drop cap or small-caps opening line. A short last page in a chapter is normal; one to three lines is not. Fix a stranded ending by tightening a few lines earlier in the chapter, never by changing the author's words without asking. Photo sections in memoir are either grouped in a plate section (better photo quality in offset printing) or placed inline (simpler for print-on-demand).

**Narrative and general non-fiction.** Recto chapter starts, a contents page, numbered figures and tables, notes and bibliography at the back. Sidebars use one consistent boxed style with a bold heading.

**Study guides, exam notes and workbooks.** These are read page by page, so the page is the unit:
- Every topic starts at the top of a page, and a unit title shares its page with the unit's first topic.
- Every page is full: the last page of a topic should reach about 80% of the text area. Fill a short page with real content (Section 5), never with padding and never by letting the next topic start mid-page.
- A question box sits directly above its answer and never splits. Each fact appears once.
- Figures sit inline inside the answer that needs them, never floated to the page top or bottom.

**Picture books (ages 2 to 8).** 32 pages is the standard (two 16-page signatures), though print-on-demand does not require it. Self-ended books lose pages 1 and 32 to the covers, leaving about 12 to 14 story spreads. Lay out by spread, put page-turn reveals on the right-hand page, keep text and faces out of the gutter, keep text inside the safe area (at least 0.375 in on KDP and 0.5 in on IngramSpark from the trim), place text on quiet areas of the art, and set it at about 18 to 24 pt. See `childrens_book_craft.md` for the text itself.

**Early readers and chapter books (ages 5 to 10).** About 16 to 20 pt for early readers and 13 to 16 pt for chapter books, line spacing 130 to 150%, ragged right rather than justified, short chapters, and frequent small illustrations. `book.py export pdf --style early-reader` sets this.

**Poetry.** Usually one poem per page, or a new page per poem with short linked poems run together. A line too long for the measure wraps with a consistent hanging indent that cannot be mistaken for a stanza indent. Break long poems between stanzas; when a stanza must split, keep at least two lines on each page.

**Cookbooks and how-to books.** A recipe or procedure never makes the reader turn the page mid-method: one page, or a spread with the photo opposite the method.

## 5. Fixing Pages

**A spill** (a chapter or topic runs a few lines onto a new page). In order: tighten wordy sentences and merge bullets that repeat a label; narrow one figure slightly, keeping labels readable; only then, and only once for the whole book, tighten line or paragraph spacing. Never set spacing for one chapter, and never change an author's sentences without approval.

**A short last page in study notes.** Fill it with real content from the same topic: a likely question with its answer, a worked example or comparison table, one-line questions and answers, or a short tip built only from facts in the text. When the topic has nothing more worth saying, trim it so it ends on the previous page instead. Never fill a page by moving a figure away from its text.

**A gap** (a page ends early mid-chapter) means something that cannot split, such as a figure, box or table row, was pushed to the next page. Shorten it, narrow it, or move it within its own section.

## 6. The Check Loop

Run this after every build that changes the text or the layout:

1. **Measure.** `book.py export pdf` reports layout problems itself. For a book written in Typst, run `python3 book-memory-bank/Production/Scripts/page_fill.py Book/main.typ --budget 40`. It lists each problem page with its chapter or topic and how full it is: `SPILL`, `SHORT` (study notes only), `GAP` and `BLANK`.
2. **Look.** Render the flagged pages and their neighbours and view several side by side:
   ```bash
   typst compile --root . Book/main.typ /tmp/page-{p}.png --ppi 40
   ```
3. **Fix** with Section 5, then measure again. Repeat until nothing is reported, or until what remains is deliberate and explained.
4. **Read a few pages at full size:** label sizes, table wrapping, list numbering, running heads.
5. **Check the links:** every cross-reference and index page number resolves, and every heading label is unique.

## 7. Parts of the Page in Study Notes

The study-notes template provides these. Use them rather than inventing new styles: a question box with source and marks followed by its answer; one callout style for tips and warnings; paired cards of equal height; tables with a repeated header row, left-aligned text and page numbers in their own column; a running header with the course and unit and a footer linking to the contents and the past question index; a two-column contents page with aligned page numbers; and a past question index after the contents, with page numbers printed from labels.

## 8. What Printers Need

| | Amazon KDP | IngramSpark |
|---|---|---|
| File | Print-ready PDF, single pages, no crop marks | PDF/X-1a:2001 or PDF/X-3:2002, single pages, no printer's marks |
| Fonts | Embedded | Embedded |
| Images | 300 ppi or more | 300 ppi or more |
| Black-and-white interiors | Grayscale images | Grayscale images, no rich or registration black |

Typst embeds fonts and writes PDF/A and PDF/UA (`--pdf-standard a-2b,ua-1`), but not PDF/X. KDP accepts Typst's PDF directly. For IngramSpark, convert the PDF to PDF/X-1a with a tool such as Ghostscript or Acrobat, especially for colour books, and check the result in their file checker. Always order a printed proof before release.

## 9. Ebooks

A reflowable EPUB has no fixed pages, so page numbers, page fill, widow control, spreads and figure positions do not carry over. What matters is clean heading levels, figures in reading order with alt text, and a valid file: run EPUBCheck (`book.py export epub` does when it is installed). Picture books and comics need fixed-layout EPUB or the retailer's own tool. Follow EPUB Accessibility 1.1: logical reading order, alt text for every meaningful image, and accessibility metadata.

## 10. Problems Seen in Real Builds

| Symptom | Cause | Fix |
|---|---|---|
| A figure appears above the next heading | The figure floats | Place it at its reference; in notes, inline |
| A chapter or topic spills a few lines onto a new page | A figure or box near the end is slightly too big, or the text runs long | Section 5 |
| A page ends early mid-chapter | A figure, box or table row cannot split | Shorten or move it within its section |
| A numbered list restarts at 1 after a figure | The figure ended the list | Continue it with `#enum(start: n, ...)` |
| Front matter spills after a spacing change | Spacing changes reached the front matter | Change spacing in the chapters only |
| A scene break vanishes | A blank line fell at a page break | Use a visible ornament |
| Table text is hard to read | Justified or centred text in narrow cells | Left-align table cells |
| A Typst `#if ... [..]` prints its `else` branch as text | Markup does not join `else` across a line break | Write the condition in code: `if a [..] else { .. }` on one expression |

## 11. Reporting to the Author

Give the file first, then the page count and trim size (and the budget, if there is one), what changed, and what was checked, with numbers: "212 pages at 5.5 x 8.5 in. Every chapter starts on a new page, no chapter ends with fewer than four lines, all scene breaks show an ornament." Name a page to look at for each change, and say which problems remain on purpose and why.

## Sources

- Amazon KDP, paperback trim, bleed and margins: https://kdp.amazon.com/help/topic/GVBQ3CMEQW3W2VL6
- IngramSpark, file creation guide: https://www.ingramspark.com/how-it-works/file-creation-guide
- The Chicago Manual of Style, parts of a book: https://www.chicagomanualofstyle.org/book/ed18/part1/ch01/toc.html
- Butterick, Practical Typography, key rules: https://practicaltypography.com/summary-of-key-rules.html
- The Book Designer, standard book sizes: https://www.thebookdesigner.com/standard-book-sizes/
- Book Design Templates, scene breaks and poetry: https://www.bookdesigntemplates.com/blogs/guides/scene-breaks-in-books and https://www.bookdesigntemplates.com/blogs/guides/formatting-a-poetry-collection
- Typst reference, page setup and PDF export: https://typst.app/docs/reference/layout/page/ and https://typst.app/docs/reference/export/pdf/
- W3C, EPUB Accessibility 1.1: https://www.w3.org/TR/epub-a11y-11/
