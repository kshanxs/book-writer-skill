# Illustration Workflow (Labelled Diagrams & Figures)

Read this file when a book needs labelled diagrams, figures or illustrations made with AI image models or vector drawing: study guides, textbooks, popular science and illustrated non-fiction. For children's picture books, use the illustration notes in `childrens_book_craft.md` instead.

## 1. Plan Every Figure in Text First

Keep a `Diagrams/diagram_plan.md` and, at the end of each chapter, a **Diagram list** table:

| ID | Title | Exact labels | Method | Status |
|---|---|---|---|---|
| D-12 | Wheat spikelet | glume, lemma, palea, awn, rachilla | image model | approved |

- **Stable IDs** (`D-12`), reserved in ranges per chapter, so figures can be added without renumbering.
- **Exact labels** are the contract. Every label must appear with exact spelling, and nothing extra.
- Draw figures **after** the text is final, so labels match the text.
- Mark the figures an examiner or reader most needs, and draw those first.

## 2. Choose the Method per Figure

Image models and vector drawing fail in different ways. Pick the method per figure, not per book.

| Use an image model for | Use vector (SVG) drawing for |
|---|---|
| Organic subjects: whole organisms, plants, organs, textures, sections that should look natural | Flow charts, maps, timelines, circuit or plasmid maps, floral formulas, tables of symbols |
| Figures with few, large labels | Dense labels, exact positions, ordered sites, formulas |

Image models garble dense labels and formulas. Vector drawings look plain for organic subjects. When an image model is unavailable, a correct vector stand-in is better than a gap. Record it in the plan as waiting for a redraw.

## 3. Style Brief

Write one style brief in the plan and give it to every drawing agent.

- White background, black outlines, flat light fills, no gradients or shadows.
- **Never encode meaning by colour alone.** Pair colour with hatching, stippling, dashed lines or a label, so the figure survives black-and-white printing and can be copied by hand.
- Straight leader lines that do not cross, each ending on the exact structure.
- Use the same colour for the same kind of thing throughout the book.
- **No title, figure number or caption inside the image.** The caption belongs to the page, below the figure, where it can be edited and numbered.

## 4. Review Every Image Before It Enters the Book

Generated figures fail confidently. Review each one yourself against its Exact labels row before using it.

1. Generated files go to `Diagrams/candidates/`, never straight into the book.
2. Check each label: present, spelt exactly, and its pointer lands on the right structure. Zoom in or crop to check small parts.
3. Check counts and arrangements the text states (number of petals or stamens, leaf arrangement, order of sites on a map).
4. Check for leftover brief text, stray marks and symbols that change the meaning.
5. **Reject on any wrong pointer or misspelt label,** and redraw with the specific fault named in the new brief. Do not accept a figure that is "mostly right".
6. Move approved files to the final folder, update the chapter's image path and set the status in the plan. Empty `candidates/` when the queue is done.

## 5. Running Drawing Agents

- Give each agent a fixed list of IDs, the style brief and the Exact labels rows, and say where to save. Agents never edit chapters.
- Image models have short quotas. When more than one account or provider is available, **split the queue between them** rather than running one long batch. Do vector work while image quota is exhausted.
- Tell agents to retry quota or capacity errors themselves and to report what is still waiting. An agent should not end its run in order to wait.
- **Never overwrite the author's own artwork.** Figures the author drew or approved in another session take priority. Check before replacing any file.

## 6. Fix Small Errors Directly

For a vector figure with a wrong position or label, edit the SVG and re-render it rather than regenerating it. Check the fix against the plan and against the figure's own key or legend.
