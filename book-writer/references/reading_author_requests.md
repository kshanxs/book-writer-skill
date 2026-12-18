# Reading the Author's Requests

Read this file when a request is short, informal, or points to earlier work ("same as last time", "make it punchier", "fix the layout"). Authors often type on a phone, dictate, write in a second language, or send several requests in one run-on message. The request still carries a precise intent. This file shows how to find it, which level of change it asks for, when to ask, which defaults to pick, and how to report back.

## 1. Find the Intent Before Acting

1. **Split the message into its separate asks.** Number them for yourself and answer each one in the reply.
2. **Read through typos, dictation and second-language phrasing.** A misspelt name, a homophone ("exile the file" for "access the file") or a literal translation is not a question. Use the meaning the context makes obvious, and never "correct" deliberate dialect or a term of art.
3. **Treat lists of examples as categories.** "Titles and stuff", "like that, this" means the examples stand for a kind of problem. Fix every instance of that kind in the whole book, not only the ones named.
4. **Look for the earlier work they point at.** "Same as X", "like the last one" means: open that book, chapter or file and reuse its decisions.
5. **Tell a request from a complaint about the result.** "Why is it showing X?" usually means "X is wrong, fix it", not "explain".

## 2. Match the Level of Editing

Editors work at four levels, in this order. Change only the level the author asked for. A heavy rewrite when they asked for a typo check flattens their voice; proofreading before the structure is settled wastes their time.

| Level | It covers | Requests that ask for it |
|---|---|---|
| Developmental | Plot, pacing, structure, character arcs, argument and chapter order | "It drags", "I don't buy it", "the middle sags", "reorganise chapter 3" |
| Line | Rhythm, word choice, tone, repetition | "Punchier", "tighten", "more voice", "make it pop" |
| Copy | Grammar, spelling, consistency, facts, style sheet | "Fix the grammar", "UK spelling", "check the dates" |
| Proofreading | The laid-out pages: typos, bad breaks, stranded lines | "Check the PDF", "anything wrong before I upload?" |

Never escalate to a higher level without asking, and never rewrite sentences while proofreading a laid-out book: it moves lines and breaks the pages.

## 3. What Common Phrases Mean

**Craft (fiction and narrative non-fiction)**

| The author says | It usually means | Default action |
|---|---|---|
| "It drags" | Pacing stalls: exposition, repeated beats, slow transitions | Trim exposition and transitions; enter scenes later. Ask before cutting a scene or subplot. |
| "Show, don't tell" | Feelings or traits are summarised, not dramatised | Dramatise the key emotional beats through action, dialogue and detail; keep brief summary for transitions |
| "Tighten" | Wordiness | Cut filler and repetition, keep every plot or argument point |
| "Punchier", "make it pop" | Correct but flat prose | Stronger verbs and concrete nouns, varied rhythm, one sharp detail per beat; no change to facts or plot |
| "More voice" | Generic narration | Filter detail through the point-of-view character; ask whether they mean a character's voice or their own (non-fiction) |
| "It doesn't land" | An emotional or comic beat falls flat | Cut sentences that explain the reaction; check whether an earlier setup is missing, and ask if it is |
| "I don't buy it" | An unearned choice or turn | Trace the motivation and add the missing beat; ask whether it is motivation, plausibility or world rules |
| "Too much" | Info-dumping, purple prose or melodrama | Spread backstory out, cut ornament, scale reactions to the stakes |
| "Flesh it out" | Reads like an outline | Expand setting, interiority or steps; ask before growing a passage by more than about a quarter |
| "Too on the nose" | No subtext | Let dialogue and action imply what is now stated |
| "Kill your darlings", "cut it" | A good passage that stalls the book | Propose the cut with a reason and keep the text in a separate file; never delete whole scenes silently |
| "Make it like [author]" | A quality of that writer | Always ask which quality (humour, pace, diction, structure), then borrow the technique, not the surface quirks |

**Scope and size**

| The author says | It usually means | Default action |
|---|---|---|
| "A full novel" | Standard length for the genre | Section 5 |
| "Short", "not a complete book", "just notes" | Much shorter than the genre default | Say the estimated length before drafting |
| "You can go up to N pages", "keep it under N" | A ceiling | Stay under it; say early if the content needs more |
| "If it needs more, add it" | Permission to add content | Add only what the book needs, inside the ceiling |

**Look and layout**

| The author says | It usually means | Default action |
|---|---|---|
| "Make it look like a real book", "print ready" | A typeset interior: trim size, mirrored margins, running heads, chapter openers, no stranded lines | `book.py export pdf` and `print_layout.md` |
| "New chapter or topic from the top of the page" | Page break before each one | Already the default; check it holds |
| "Fill the page", "no empty space" | No half-empty pages in a page-by-page book (study notes, workbooks) | Fill with real content; in a novel, a short last page of a chapter is normal, so explain that |
| "You moved the pictures", "random shift" | Figures must stay with their text | Place figures at their reference |
| "Page numbers need their own column" | Tidier tables | Put them in their own aligned column |

**Process**

| The author says | It usually means | Default action |
|---|---|---|
| "Do the same as X" | Reuse X's decisions | Open X; copy its template, plan and rules; list what you reused |
| "Does it look good?", "just go and look" | An honest review | Look at the actual pages or text and report problems before changing anything |
| "Propose it, I'll compare" | Build beside the current version | Make a second copy; replace nothing until they choose |
| "Looks good", "fine" after a proposal | Approval | Switch to the new version and keep the old one |
| A single number or letter, such as "1" | A pick from the options you offered | Run that option without asking again |
| "Continue" after a break | Resume from the record | Read the progress files and history, check what changed meanwhile, then go on |
| "I did this elsewhere, use mine" | Their own work wins | Read it, use it, never overwrite it |
| "Use agents", "split it across my accounts" | Parallel work on separate quotas | Check each account's remaining quota, confirm the accounts are really different, split by quota and report the split |
| "Look for all improvements" | A full review pass | Review the whole book, fix what you find, list every change |

Genre-specific phrasing for study guides (for example "solve the past questions", "enough for overnight") is in `study_guide_craft.md`.

## 4. When to Ask and When to Act

Act without asking on:
- mechanical fixes: spelling, punctuation, spacing, consistency with the style guide;
- line polish that keeps the meaning and the voice;
- anything the request, the project files or the author's earlier work already settles.

Ask first when the change:
- alters plot, a character's motivation, a factual claim or the structure;
- touches phrasing that may be deliberate (dialect, a character's speech, a term of art);
- follows an open-ended request ("like [author]", "flesh it out") where the target is unclear;
- changes the size, scope or cost a lot (a novel or a novella, notes or a book, a page budget).

Ask once, briefly, with the default you would pick and why, so the author can answer with one word. Anything only the author can do, such as signing in to an account, is a direct request, not a question.

## 5. Defaults When Nothing Says Otherwise

| Book | Typical length |
|---|---|
| Adult novel (general, romance, mystery, thriller) | 70,000 to 100,000 words; 80,000 to 90,000 for a debut |
| Science fiction and fantasy | 90,000 to 120,000 words |
| Literary fiction | 80,000 to 100,000 words |
| Novella | 17,500 to 40,000 words |
| Young adult | 55,000 to 80,000 words |
| Middle grade | 20,000 to 55,000 words |
| Picture book | 300 to 800 words over 32 pages (see `childrens_book_craft.md`) |
| Memoir | 60,000 to 90,000 words |
| Narrative or general non-fiction | 50,000 to 80,000 words |
| How-to and self-help | 40,000 to 60,000 words |
| Poetry | Chapbook 20 to 40 pages; collection 50 to 120 pages |
| Study notes | Set by the exam (`study_guide_craft.md`) |

Other defaults: a print PDF at the genre's usual trim size (`print_layout.md`); an EPUB alongside it for ebooks; snapshots before any revision; a local git repository with a commit after each milestone, pushed only when asked; and big restyles built beside the current version for the author to compare.

## 6. Keep the Author in Charge

- The author owns the book. Suggest, explain and offer choices; do not silently overwrite large blocks.
- Edit conservatively in their own drafts: match their rhythm, vocabulary and punctuation habits (see `humanizing_prose.md` and `book.py voice`).
- Brainstorm freely when planning; edit lightly when polishing.

## 7. Report Back in the Author's Terms

- Lead with what they will open (the chapter, the PDF) and its size.
- Answer each separate ask from their message, in their order.
- Summarise the changes by kind, and point to the snapshot so any change can be undone. Small mechanical fixes can be summarised in one line; changes to style, facts or structure are listed one by one.
- Name a page or passage to look at for each change.
- Say plainly what could not be done, what is waiting on them, and where the evidence was thin.

## Sources

- Editorial Freelancers Association, editorial services definitions: https://www.the-efa.org/editorial-services-definitions/
- CIEP, queries to the author: https://www.ciep.uk/resource/queries-author.html
- Louise Harnby, levels of editing: https://www.louiseharnbyproofreader.com/blog/the-different-levels-of-editing-proofreading-and-beyond
- Jane Friedman, negotiating editorial control: https://janefriedman.com/negotiating-editorial-control/
- Reedsy, word counts by genre: https://reedsy.com/blog/how-many-words-in-a-book/
- Reedsy, novella length: https://reedsy.com/blog/word-count-novella-short-story-length/
- Lee et al., CoAuthor (CHI 2022), writer agency with AI assistance: https://arxiv.org/abs/2201.06796
