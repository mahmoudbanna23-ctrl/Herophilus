# S4 batch 1 — the subject page (Herophilus redesign)

Draw the redesigned SUBJECT page (what a student sees after picking a subject on home). Static
design mock, not app code. Write ONLY inside `progress/redesign-2026-12/screens/subject/`, plus the
one token fix in step 0 inside `progress/redesign-2026-12/system/tokens.css` (and its NOTES.md).
No git, no network, no deletes, no stopping processes. Your sandbox cannot render: source checks only.

## Read first
- `../../system/tokens.css`, `../../system/index.html`, `../../system/NOTES.md` — the approved design
  system (owner approved 2026-12-20). Use ONLY its tokens and components. Link tokens.css by
  relative path; do not copy values.
- `../../icons-c-flat/index.html` + `render/home-r4.png` there — the approved home screen.
- What the live app's subject page actually holds: `app/js/render.js` (find the subject/module
  view; grep "Practise all", "Unanswered", "Paper 1", mock exam, review, theory, source/bank
  filter) and `ref/modules.js` in this folder, a copy of the live chapter list -- do NOT open anything under `app/data/` (MODULES[].groups[].chapters[], chapters are
  ["id","name"] tuples). Every feature the live page has must appear in the design; invent no new
  features. List the features you found in NOTES.md with the render.js line numbers.

## Owner rulings
- Plain calm page: same palette and gold, NO harbour painting (that is home only). Flat style, no
  emoji, no people/faces, no neon, no glassy blur, radius 2/6/12 only, calm adult copy.
- Laptop and iPad first.

## Step 0 — token fix
In dark theme the Self assessment bank tag is too close to the Endpoint olive. Shift Self
assessment toward a muted teal in both themes; re-measure its text contrast (>= 4.5:1) and record
it in `../../system/NOTES.md` under `## Round 3`.

## Deliverables (in this folder)
Sample subject: **Pediatrics** (it has the most features: Paper 1 / Paper 2 split, four banks).
Use its real chapter groups and names from modules.js; plausible progress numbers are fine but
mark them as sample data in NOTES.md.
1. `laptop.html` — 1440 wide, full page height (scrolls): header like home (wordmark, nav, due
   count) without painting; subject title block with overall progress; the action row (Practise
   all, Unanswered — Paper 1 / Paper 2, Mock exam, Review deck, theory/reading where the live app
   has it); source/bank filter; chapter list grouped as in MODULES with per-chapter question count,
   progress, theory availability, and greyed empty / locked rows as in the system board.
2. `ipad-landscape.html` — 1180 x 820 viewport, same content reflowed.
3. `ipad-portrait.html` — 820 x 1180 viewport (portrait is a different picture: reflow, do not
   just shrink).
4. `NOTES.md` — feature list with sources, layout decisions, anything you could not place.
Checks: UTF-8 + `<meta charset="utf-8">` first, every var() defined in tokens.css (script it), no
colour literals outside tokens.css, touch targets >= 44 px on the iPad files.
