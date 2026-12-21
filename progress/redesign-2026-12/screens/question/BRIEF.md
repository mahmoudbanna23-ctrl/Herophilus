# Run: lamp polish + question page round 1

Owner 2026-12-21: approved the warm subject page ("fine"), asked to fix the lamps and start the
question page. Two parts, in order. You cannot render; do source checks only.

Write grant (explicit, narrow): ONLY inside
`progress/redesign-2026-12/screens/subject/warm/svg/` (Part A) and
`progress/redesign-2026-12/screens/question/` (Part B). Never open `app/data/` or anything in
`app/`; everything you need is copied into `screens/question/ref/`. No git, network, deletes, or
process kills.

## Part A — lamp polish (warm subject page)
Files: `../subject/warm/svg/lamp-new.svg`, `lamp-started.svg`, `lamp-finished.svg`. The reviewer
of round 2 (`../subject/warm/render/check-2.md`, look at `../subject/warm/render/r2-laptop-part2.png`):
1. Finished lamp halo reads as a hatched, scribbled circle at 36 px. Draw two plain concentric
   rings, flat, no hatching, no blur.
2. New lamp nozzle is long, straight and sharp-angled, slightly teapot-like. Give the nozzle a
   small upturned wick lip and/or a fuller, lower body so it reads as a Greek clay oil lamp.
3. Started lamp flame is about 6 px tall. Enlarge it about 25%.
Keep the three files' sizes, viewBox and colours; same lamp body across all three states.
Re-run `../subject/warm/check_warm.py` after; it must still pass.

## Part B — question page, round 1
The screen where a student answers one question. Project rule: "alive to browse, calm to read":
this page is CALM. No painting, no strip, no meander, no lamps, nothing that moves. Use the warm
palette so the student does not jump from a warm subject page into a cold one: load
`../../system/tokens.css` then `../subject/warm/tokens-warm.css`. Ornament allowed: at most the
home's thin gold hairline with a small middle diamond under the header, once.

### Read first
- `ref/quiz.js` lines 338-466 (`vQuiz`): every control the live question screen draws, and in what
  order (reading head, tools row, stem with highlight pens, figure, options with strike buttons,
  actions, confidence buttons, explanation, notes, flag, jump, report, exam clock, two-right
  notice). Also `pick`, `reveal`, `setConf`, `markbar`, `openJump` for what each control does.
- `ref/sample-question.json` (real Pediatrics question, House bank, also printed in Self
  assessment; `answer` follows the app's convention in quiz.js) and its figure `ref/q-pd-hd-6.jpg`.
- `../../system/tokens.css`, `../../system/NOTES.md`, `../subject/warm/tokens-warm.css`,
  `../subject/warm/warm.css`, `../subject/warm/render/r2-laptop-view.png` (the approved warm
  subject page: reuse its header, buttons, tags, type).

### Make
`question.css`, `build_question.py` (writes all pages from the sample JSON; no hand-copied text),
`check_question.py`, `NOTES.md`, `svg/` if any icon is needed, and these pages:
- `laptop-unanswered.html`, `laptop-answered.html`, `laptop-exam.html`, `laptop-light.html`
  (light theme, unanswered) — width 1440
- `ipad-land-unanswered.html`, `ipad-land-answered.html` — 1180x820
- `ipad-port-unanswered.html`, `ipad-port-answered.html` — 820x1180

States:
1. Unanswered: question 8 of 20 in the chapter, nothing picked, one option struck out to show the
   strike control.
2. Answered: the student picked a WRONG option. Wrong pick and right answer are told apart by an
   icon and a word, never colour alone. Confidence buttons shown, explanation open, source line,
   bank tags (House + Self assessment, hues from the warm tokens), one phrase in the stem
   highlighted with a pen to show that tool.
3. Exam (laptop only): mock-paper mode, exam clock in the reading head showing 12:40 left, no
   answer revealed, whatever vQuiz hides in exam mode stays hidden.

Reading comfort decides everything: stem and explanation at a comfortable measure (about 60-72
characters per line), generous line height, explanation split into its paragraphs as the text
gives them. The explanation is long (~3,100 characters); it must read well, not as a wall. The
figure sits between stem and options at a sensible size, never wider than the text column, and
keeps its `imgAlt`. Options are large, easy targets with letter keys A-E visible; iPad targets
>= 44 px. On laptop the primary actions stay reachable without hunting (decide where; say why in
NOTES.md). iPad portrait must not squeeze: stack what needs stacking.

Keep every control vQuiz draws and its wording. Add no features. If a control looks redundant, keep
it and say so in NOTES.md.

### Never
Emoji, people drawn by you, neon, purple, lens flare, glass blur, letter-like art, radii other than
2/6/12, colour literals outside the token files and `svg/`, any edit to `../../system/` or
`../subject/` (except Part A's three SVGs), anything that moves (list where motion would go in
NOTES.md), decoration behind reading text.

### Done when
All files exist; `check_question.py` passes: every var() defined, no stray colours, text pairs
>= 4.5:1 and controls >= 3:1 in dark and light (table in NOTES.md), every vQuiz control present
on each page (list them), stem/options/explanation text identical to the sample JSON, iPad targets
>= 44 px. NOTES.md lists decisions and measured numbers.
