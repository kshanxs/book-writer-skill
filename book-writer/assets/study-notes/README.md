# Study Notes Template

A Typst template for study guides, exam notes and revision books that readers print and revise from. For novels, memoir and general non-fiction, use `book.py export pdf` instead, which sets Markdown chapters with `Production/Print/trade.typ`. The layout rules behind it are in [print_layout.md](../../references/print_layout.md).

## Set Up

Copy the `Book/` folder into the project root, then build and check from the project root:

```bash
mkdir -p Manuscript
typst compile --root . Book/main.typ Manuscript/BOOK.pdf
python3 book-memory-bank/Production/Scripts/page_fill.py Book/main.typ --budget 40
```

Needs [Typst](https://typst.app/open-source/); tested with Typst 0.15. The page-fill check is part of Book Tools in `book-memory-bank/Production/Scripts/` and needs only Python 3.8+ besides Typst.

| File | What it is |
|---|---|
| `Book/template.typ` | Page setup and the parts every page uses |
| `Book/main.typ` | Cover, contents and the list of chapter files |
| `Book/00_guide.typ` | How to use the notes and the past question index |
| `Book/01_unit1.typ` | A sample unit: question boxes, a figure, cards, a callout and a one-mark question |
| `Book/figures/` | Figures, as SVG or PNG |

The sample topics are deliberately short, so the checker reports them. Replace them with the real notes.

## Parts

| Write | To get |
|---|---|
| `= Unit I: Title <unit-1>` | A unit title. It shares its page with the first topic. |
| `== 1. Topic` | A topic. Every topic starts at the top of a new page. |
| `#q("7", "Paper 2025")[Question?] <pyq-4>` | A question box with its source and marks. It never splits and never leaves its answer. |
| `#ans` | The answer label, directly under the question |
| `#fig("figures/x.svg", [Caption.], width: 70%)` | A figure exactly where it is written, with a numbered caption below it |
| `#beside([Text], "figures/x.png", [Caption.])` | A short description beside its figure |
| `#one[Question?][Answer.]` | A one-mark question and answer |
| `#tip[...]`, `#trick[...]` | The single callout style |
| `#cards("Answer plan", [...], "Quick recall", [...])` | Two cards side by side, always the same height |
| `#pg(<pyq-4>)` | The printed page number of a label, as a link |
| `#nofill()` | Excludes the current page from the page-fill check. Use it rarely. |

Label every question (`<pyq-4>`, `<imp-3>`) so the past question index can print its page with `#pg`. A missing label prints a dash instead of a wrong number.

## The Page-Fill Check

`page_fill.py` (in `book-memory-bank/Production/Scripts/`) renders each page at low resolution, measures how far down the text area the content reaches, and names the topic on each page:

| Flag | Meaning | Usual fix |
|---|---|---|
| `SPILL` | A topic's last page holds only a few carried-over lines | Trim wordy lines, or add enough real content to earn the page |
| `SHORT` | A topic's last page ends well above the bottom | Add a question, worked example or table that belongs to the topic |
| `GAP` | A page inside a topic ends early | A question box, figure or table was pushed over: shorten or narrow it |
| `BLANK` | An empty page | Remove the forced page break |

Options: `--min 0.8` sets the lowest acceptable fill, `--spill 0.25` the spill limit, `--budget 40` the most pages allowed, and `--all` lists every page. It exits with 1 when something needs fixing, so it can run after every build.
