# Study Guides, Exam Notes & Textbooks

Read this file when the book teaches a syllabus: exam-preparation notes, a revision guide, a course companion or a textbook. These books are judged by one question: can the reader learn it, remember it and write it in an exam? Narrative craft rules (scene tension, dialogue, cold reads) do not apply. The prose and humanizing rules still do.

## 1. Settle Scope Before Outlining

Ask these before writing an outline. Each answer changes the size of the book.

| Question | Why it matters |
|---|---|
| Notes or a full book? | Exam notes are a fraction of the length of a textbook. A full chapter per topic is wasted work when the reader wanted revision notes. |
| Which syllabus, word for word? | Get the official syllabus as text (transcribe a screenshot or PDF to `syllabus.md`). Every syllabus word must be covered, and nothing outside it needs depth. |
| Exam date | Sets the order of work: write the most-asked topics first and keep a study plan in the book. |
| Exam pattern | Marks per question, choice per unit, compulsory short-answer question. This decides the length of each topic's answer. |
| Reader's level and language | Decides sentence length, terminology and whether to give local or older textbook names. |

Record the answers in `Core/projectbrief.md` and a short `Outlines/Notes_Format.md` that every writer, human or agent, follows.

## 2. Research the Exam, Not Only the Subject

- **Past questions decide the priorities.** Collect past papers for the exact course code first, then papers from institutions that teach the same syllabus. Record each question word for word with source, year, question number and marks.
- **Label the source honestly.** Keep questions from the reader's own institution separate from those of other institutions, and never present a predicted question as a past one.
- **Track coverage.** Map every past question to the heading that answers it. A question with no answer in the notes is a gap: add the answer once, in the right section.
- Use `research-dojo` if it is installed, and keep unconfirmed facts out of the notes (see Section 6).

## 3. Topic Structure

Every topic uses the same skeleton, so the reader always knows where to look.

1. **Heading** in syllabus order, phrased the way the exam phrases it.
2. **Key facts** table at the top: the five to eight facts a short answer needs.
3. **Opening:** two or three plain sentences on what the topic is and why it matters.
4. **Content headings** in the order the exam expects (for example Origin, Description, Uses, or Definition, Principle, Steps, Applications). Under each heading, one to three plain sentences that explain the idea, which can open a written answer, then short bullets with one fact each.
5. **Figure** where an examiner expects a labelled diagram (see `illustration_workflow.md`).
6. **Optional memory trick:** one line, built only from facts in the text.
7. **Exam corner:** a long-answer plan (headings in order plus the diagram to draw), a short-note version and one-line questions with answers.

End each unit with a **quick revision** table covering the whole unit on one or two pages.

## 4. Style: Teach, Then List

The most common failure is a fact sheet that floods the page. Readers cannot revise from it.

- **Lead before bullets.** Each heading opens with a sentence that explains the idea. Bullets follow.
- **Bold sparingly.** Bold the bullet label and at most one key exam term per bullet. Never bold whole sentences.
- **One box style.** Use a single callout style for tips and warnings. Several box colours and shapes compete for attention and make every page look busy.
- **Few numbers, each with its year.** Prefer the three numbers an examiner will ask for over twenty that no one will remember.
- **Give alternative names** where textbooks differ, and say which one is safe to write in the exam.
- **One body font, generous line spacing.** Keep compact spacing for indexes, tables and front matter only.

## 5. Past Question Index

When past questions exist, put an index after the contents page.

- **List each question once**, word for word, grouped by unit and topic, with source, year and marks. Where one question covers several topics, list it under the main one and point to it from the others.
- **Link every question to its answer** and print the page number beside the link, in its own table column. Generate page numbers from the links at build time so they never go stale.
- **Tag each topic** under its heading with the years it was asked, linking back to the index. Topics never asked say so.
- **Do not repeat question lists** in the exam corners. Keep a tag and a link there.

## 6. Accuracy Gates

- Never invent a fact. Leave an unconfirmed fact out, or write it in a safe general form, and never ship `[UNVERIFIED]` tags in the notes.
- After any rewrite, check that every heading, anchor, link, image path, caption and past-question line is unchanged, and that no number from the old text has disappeared. Restyling should not change content.
- Run a link check: every internal link resolves and every heading id is unique.

## 7. Layout for Print

Readers print these books and revise from paper.

- **Major topics start on a new page,** but a page that would end more than about a third empty should let the next topic follow. Measure blank space per page after each build rather than guessing.
- **Keep a heading with its first paragraph,** and let long tables flow across pages with repeated header rows.
- **Captions sit below figures, never inside the image** (see `illustration_workflow.md`).
- **Float figures** near their reference so they do not leave gaps in the text.
- Add bookmarks and links back to the contents page and the past question index.

## 8. Propose Big Changes Side by Side

For a restyle or redesign, build the new version on a separate branch or folder and give the author both PDFs to compare. Merge only after they choose. Keep a copy of the old PDF until the new one is accepted.
