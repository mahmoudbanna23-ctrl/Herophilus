# Theory reader, round 1

Build: `python build_theory.py`, `python render.py`, `python check_theory.py --table`.
`render.py` replaces `../../page.ps1`, which the machine's script policy refused (not overridden).

## Decisions
- Marble tokens and the question-page header (hairline + middle diamond, once). No art, motion or decoration.
- Dark A4 sheet = `--fill-hover` #29313B on room #15181E (1.35:1, lighter stone). Light = `--fill-surface` #F3F5F6 on #E9EDF0 (1.08:1, pale marble; the hairline border carries the edge).
- Reader keeps the app's single A4 page, not a two-page spread. Laptop 509x720 at 15px; iPad landscape 467x660 at 14.5px.
- Book: six columns share three (Disease/Agent/Incubation, Prodrome/Rash, The give-away), source order kept. A page break splits between rows; the header repeats, marked "table continues" / "table continued". If no row fits under the header, the section heading moves with the table.
- Continuous document: one 580px prose column (610px iPad portrait); tables up to 1040px. iPad portrait: the six-column table is one labelled card per disease. Chosen over fixed columns: nothing hides or scrolls, and the give-away is on every card.
- The live app always opens a lecture in the book reader; `doc-*` is the same content laid out continuously, as the brief asked.
- Page numbers and running head come from a small script in the two book pages. Page turn and buttons are static.
- `vTheory` icons (scroll, module icons) left off; only pediatrics.svg exists in the approved set. No module card art.
- The source's warning sign is forced to text presentation (U+FE0E) so it is not a colour emoji. The sample has no flow chart, so none is drawn.
- Progress track is `--fill-disabled` so the gold fill reads (5.84 dark, 5.29 light). The faint track itself is under 3:1 against the room; "Page X of Y" says the same.
- Specimen numbers (no chips on the pages). Home: ENT 30, Ophthalmology 36, Neuropsychiatry 36 lectures (Pediatrics 51 is real). List, sections/must-know/linked Qs: febrile child and meningitis 10/6/21, bacterial infections and Kawasaki 8/5/12, vesicular 7/4/9, immunity 8/4/10, vaccination 6/3/7, allergy 7/3/11, pneumonia 6/4/14, asthma 9/5/18, bronchiolitis 5/3/8. Maculopapular exanthems is real. "Review due 38" copied from the question page.
- Top bar: the approved home (Home, Subjects, Mock exams, Review) names no item for notes, so none is marked current on theory pages.
- Header hairline is gold (reverted by main chat, see end) (`--line-control`) on all theory pages, gold only on the diamond. The approved question page CSS and pixels actually draw it gold (`--tx-accent`), against check-1 item 6.
- Measure: intro and home blurb full lines 62-72 characters, measured per line by check_theory.py.
- Book sheet has an explicit A4 width; aspect-ratio alone let contents stretch it. Paging runs after load. No section heading starts below 80% of a page.
- `book-light-laptop.html` added. Current renders are `render/r2-*`; `-pN` files are extra book pages.
## Contrast (from check_theory.py)
| theme | foreground | background | ratio | need | result |
|---|---|---|---:|---|---|
| dark | --tx-primary #ECEAE4 | --bg #15181E | 14.78 | 4.5 | pass |
| dark | --tx-primary #ECEAE4 | --fill-surface #1E232B | 13.12 | 4.5 | pass |
| dark | --tx-primary #ECEAE4 | --fill-hover #29313B | 10.93 | 4.5 | pass |
| dark | --tx-muted #BDC3CC | --bg #15181E | 10.02 | 4.5 | pass |
| dark | --tx-muted #BDC3CC | --fill-surface #1E232B | 8.90 | 4.5 | pass |
| dark | --tx-muted #BDC3CC | --fill-hover #29313B | 7.42 | 4.5 | pass |
| dark | --tx-accent #CDA853 | --bg #15181E | 7.89 | 4.5 | pass |
| dark | --tx-accent #CDA853 | --fill-surface #1E232B | 7.01 | 4.5 | pass |
| dark | --tx-accent #CDA853 | --fill-hover #29313B | 5.84 | 4.5 | pass |
| dark | --tx-primary #ECEAE4 | --fill-endpoint #493A22 | 9.13 | 4.5 | pass |
| dark | --tx-primary #ECEAE4 | --fill-selected #263C50 | 9.46 | 4.5 | pass |
| dark | --tx-primary #ECEAE4 | --fill-disabled #29313B | 10.93 | 4.5 | pass |
| dark | --tx-on-brand #F6F7F8 | --blue #4074AB | 4.55 | 4.5 | pass |
| dark | --tx-on-brand #F6F7F8 | --fill-gold-hover #3E72A9 | 4.68 | 4.5 | pass |
| dark | --tx-muted #BDC3CC | --fill-disabled #29313B | 7.42 | 4.5 | pass |
| dark | --line-control #939DAA | --bg #15181E | 6.47 | 3 | pass |
| dark | --line-control #939DAA | --fill-surface #1E232B | 5.75 | 3 | pass |
| dark | --line-control #939DAA | --fill-hover #29313B | 4.79 | 3 | pass |
| dark | --line-focus #729FCF | --bg #15181E | 6.41 | 3 | pass |
| dark | --line-focus #729FCF | --fill-surface #1E232B | 5.69 | 3 | pass |
| dark | --line-focus #729FCF | --fill-hover #29313B | 4.74 | 3 | pass |
| dark | --gold #CDA853 | --fill-disabled #29313B | 5.84 | 3 | pass |
| dark | sheet #29313B | room #15181E | 1.35 | lighter, not white | pass |
| light | --tx-primary #222C36 | --bg #E9EDF0 | 12.04 | 4.5 | pass |
| light | --tx-primary #222C36 | --fill-surface #F3F5F6 | 12.96 | 4.5 | pass |
| light | --tx-muted #46525E | --bg #E9EDF0 | 6.78 | 4.5 | pass |
| light | --tx-muted #46525E | --fill-surface #F3F5F6 | 7.30 | 4.5 | pass |
| light | --tx-accent #745818 | --bg #E9EDF0 | 5.66 | 4.5 | pass |
| light | --tx-accent #745818 | --fill-surface #F3F5F6 | 6.09 | 4.5 | pass |
| light | --tx-primary #222C36 | --fill-endpoint #E9D9B8 | 10.18 | 4.5 | pass |
| light | --tx-primary #222C36 | --fill-selected #D7E4F1 | 10.97 | 4.5 | pass |
| light | --tx-primary #222C36 | --fill-disabled #E0E6EB | 11.26 | 4.5 | pass |
| light | --tx-on-brand #F6F7F8 | --blue #285B90 | 6.55 | 4.5 | pass |
| light | --tx-on-brand #F6F7F8 | --fill-gold-hover #306399 | 5.81 | 4.5 | pass |
| light | --tx-muted #46525E | --fill-disabled #E0E6EB | 6.35 | 4.5 | pass |
| light | --line-control #677583 | --bg #E9EDF0 | 4.01 | 3 | pass |
| light | --line-control #677583 | --fill-surface #F3F5F6 | 4.32 | 3 | pass |
| light | --line-focus #285B90 | --bg #E9EDF0 | 5.97 | 3 | pass |
| light | --line-focus #285B90 | --fill-surface #F3F5F6 | 6.42 | 3 | pass |
| light | --gold #745818 | --fill-disabled #E0E6EB | 5.29 | 3 | pass |
| light | sheet #F3F5F6 | room #E9EDF0 | 1.08 | lighter, not white | pass |

- Main chat after round 2: header hairline back to gold (`--tx-accent`), matching the approved question page; FIX-1 item 6 rested on a wrong premise.
