# Print Layout for Study Guides and Exam Notes

Read this file when the book will be printed or read as a PDF and the author cares how the pages look: exam notes, revision guides, illustrated non-fiction. It covers how to build the PDF, the page rules, and the check loop. Content rules are in `study_guide_craft.md` and figure rules in `illustration_workflow.md`.

## 1. Build the PDF from Typst Source

Write the notes directly in Typst, using the template in `assets/print-notes/`. Copy its `Book/` folder into the project root, keep one `.typ` file per unit, and build with:

```bash
mkdir -p Manuscript
typst compile --root . Book/main.typ Manuscript/BOOK.pdf
```

Why Typst source rather than Markdown converted by Pandoc:
- **One source of truth.** Question boxes, figures and labels are written once, where they belong. Nothing rewrites the text on the way to the PDF.
- **Page numbers come from labels.** `#pg(<pyq-4>)` prints the page where that question sits, so the past question index stays right after every edit.
- **No patching scripts.** Converting Markdown and then rewriting the output with regular expressions works for a first draft, but it grows into per-topic special cases that break whenever the text changes. If the book already exists in Markdown, convert it to Typst once and edit the Typst from then on.

Keep the Markdown chapters and `book.py export` only when the author also wants Word or EPUB.

## 2. The Page Rules

These are the rules authors ask for once they see a draft. Apply them from the first build.

1. **Every topic starts at the top of a page.** A unit title shares its page with the unit's first topic. Never let the next topic start halfway down a page, even when the previous page is short.
2. **Every page is full.** The last page of each topic should reach at least about 80% of the text area. Pages with a few carried-over lines are not acceptable. The cover, contents and an occasional deliberate exception are the only short pages.
3. **A figure stays with its answer.** Place it right after the point it illustrates, or beside a short description. Never float figures to the top or bottom of the page to fill space, and never let a figure land on another topic's page.
4. **The question is followed by its answer.** The question box sits directly above the answer and never splits across pages. Each fact appears once: remove summary boxes that repeat the revision sheet.
5. **The page budget is a ceiling.** When the author names a size ("up to 40 pages"), stay under it. If the content needs more, say so before growing the book.

## 3. Filling a Short Page

Fill the gap with real content from the same topic, in this order:

1. A likely exam question with its answer, from the past questions or the syllabus.
2. A worked example, comparison table or classification the topic needs.
3. One-line questions and answers on the topic.
4. A short exam tip or memory trick, built only from facts in the text.

Never pad, never repeat content from another page, and never fill a page by moving a figure away from its answer. When the topic genuinely has nothing more worth saying, trim it instead so that it ends cleanly on the previous page.

## 4. Fixing a Spill

When a topic runs a few lines onto a new page, fix it in this order:

1. Tighten wordy sentences and merge one-fact bullets that repeat a label.
2. Narrow one figure in the topic slightly, keeping every label readable at print size.
3. Only then, and only once for the whole book, tighten line spacing or paragraph spacing. Never set spacing per topic. Hand-tuned exceptions break on the next edit.

## 5. Parts of the Page

The template provides each of these. Use them rather than inventing new styles.

- **Question box and answer:** source and marks in the box (`Paper 2025`, `Important`), the question in bold, then the answer. Label every question so the index can find it.
- **One callout style** for tips, tricks and warnings. Several box colours on one page make it look busy.
- **Paired cards** (answer plan and quick recall) side by side, always the same height.
- **Tables:** header row repeated on every page, text left-aligned and not justified, page numbers in their own column.
- **Running header and footer:** the course on the left and the current unit on the right, then a footer with links to the contents and the past question index and the page number.
- **Contents:** two columns, unit rows shaded, every page number aligned in one column.
- **Past question index** after the contents: each question once, with marks, source, and its page number from `#pg`.

## 6. The Check Loop

Run this after every build that changes the layout or the text:

1. **Measure.** `python3 Book/page_fill.py Book/main.typ --budget 40` lists each problem page with its topic and how full it is.
2. **Look.** Render the flagged pages and their neighbours and view them side by side. A few pages in one image shows spills and gaps at a glance:
   ```bash
   typst compile --root . Book/main.typ /tmp/page-{p}.png --ppi 40
   ```
3. **Fix** with Sections 3 and 4, then measure again. Repeat until the checker reports nothing to fix.
4. **Read at full size.** Check a few pages at print resolution: label sizes, table wrapping, numbering.
5. **Check the links.** No `#pg` prints a dash, every question in the index points at its own answer, and every heading label is unique.

## 7. Problems Seen in Real Builds

| Symptom | Cause | Fix |
|---|---|---|
| A figure appears above the next topic's heading | The figure floats | Place figures inline, never as floats |
| A topic spills two lines onto a new page | A figure or box near the end is slightly too big | Narrow the figure or tighten that topic's text |
| A page ends early in the middle of a topic | A question box or figure cannot split and was pushed over | Shorten the block, or move the figure within its own answer |
| A numbered list restarts at 1 after a figure | The figure ended the list | Continue it with `#enum(start: n, ...)` |
| Contents or index pages spill after a spacing change | Spacing changes reached the front matter | Change spacing in the unit chapters only |
| Wrapped contents entries look cramped | Line spacing in the contents is too tight | Give contents entries their own line spacing |
| Table text is hard to read | Justified or centred text in narrow cells | Left-align table cells |
| A label in a figure sits on top of the drawing | The label overlaps the artwork | Move it, or give it a white outline |
| Two pages of the index hold one row each | The table splits badly | Let long tables flow with repeated headers and check where they break |

## 8. Reporting to the Author

Give the PDF link first, then the page count against the budget, what changed, and what was checked, with numbers: "35 pages (budget 40). Every topic starts on a new page; every page except the contents is at least 90% full; all 13 past questions link to their answers." Name a page to look at for each change. When a short page remains on purpose, say which one and why.
