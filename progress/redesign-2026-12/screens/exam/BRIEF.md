# Run: S4 batch 2 — mock exam, results, review deck, weakest chapters (round 1)

Owner approved the home, the system board, the warm subject page and the marble question page.
This run designs the screens around a paper and around what went wrong. You cannot render; do
source checks only.

Write grant (explicit, narrow): ONLY inside `progress/redesign-2026-12/screens/exam/`. Read-only:
`../question/`, `../subject/warm/`, `../../system/`, `../../icons-c-flat/`. Never open `app/` or
`app/data/`; everything you need is copied into `ref/`. No git, network, deletes, or process kills.

## Read first
- `ref/quiz.js`: `vMock` (line 1262) and `mockAdjust` (1239) = mock setup and its topics/sources
  sheet; `examConfirmFinish` (656) = hand-in dialog; `examFinish` (665) = score dialog;
  `examReview` (705) = going back through the paper (it reuses the question page — NOT redesigned
  here); `finishSet` (564) + `vResults` (595) = session result; `vReview` (1126) = review deck;
  `weakChapters` (1032) + `vWeak` (1076) = weakest chapters. `WEAK_MIN` is 5.
- `ref/sample-data.json`: REAL module names, pool sizes, bank names + counts, question stems and
  chapter names (read from the app). Its `note` says which numbers are specimen. Every name, stem
  and count that is real must come from this file through the build script — no hand-typed names.
- Approved looks to match: `../question/render/r2-laptop-answered-view.png` +
  `../question/tokens-marble.css` + `../question/question.css` (marble family);
  `../subject/warm/render/r4-laptop-view.png` + `../subject/warm/tokens-warm.css` +
  `../subject/warm/warm.css` (warm family); `../../system/tokens.css` + `../../system/NOTES.md`.
  Reuse their header, buttons, tags, type scale and the `icon()` stroke icons in
  `../question/build_question.py`.

## Which palette where
- Marble (load `../../system/tokens.css` then `../question/tokens-marble.css`): the answer family —
  mock setup, topics sheet, hand-in dialog, score dialog, session result. CALM: no painting, no
  strip, no lamps, nothing that moves.
- Warm (load `../../system/tokens.css` then `../subject/warm/tokens-warm.css`): the browse lists —
  review deck, weakest chapters. No painted strip on these two (that belongs to subject pages);
  at most the thin gold hairline with the small middle diamond under the header, once.

## Added after run 1 (it stopped, correctly, on missing topic data)
`ref/sample-data.json` now has `groups.<module>`: every topic group with its chapters, each chapter's
real `mockable` count and per-bank counts (`banks`: bank id -> n). Use it for the topics sheet and
for group chip counts. If any other number is missing, do NOT stop: use a specimen value, mark it
"specimen" in NOTES.md, and carry on.

## Make
`exam.css` (shared layout; palette comes only from the token files), `build_exam.py` (writes every
page from `ref/sample-data.json`), `check_exam.py`, `NOTES.md`, `svg/` if an icon is needed, and:

Marble
- `mock-setup-laptop.html` (1440), `mock-setup-ipad-port.html` (820x1180): step 1 modules —
  Pediatrics and ENT on, Ophthalmology off, Neuropsychiatry on with summary
  "20 of 35 chapters · 1 of 2 sources ›" (20 and 1 specimen; 35 = its real
  `chaptersWithQuestions`); other "on" subjects show "All chapters · all sources ›". Module chip
  counts = real `mockable`. Step 2 length: the 10 / 20 / 40 cards with minutes from `examMins`,
  pool line "4600 questions in the selected pool." (no thousands comma: the live code prints the raw number) (specimen — Neuropsychiatry is partly off, so
  it is not a plain sum; say so in NOTES).
- `mock-topics-laptop.html`: the `mockAdjust` sheet for Pediatrics over the dimmed setup page:
  Sources bar with its banks and counts (one bank switched off), Topics bar All / None, the group
  chips with counts, one group opened to show its chapter chips, Done button.
- `mock-handin-laptop.html`: hand-in dialog ("Hand in the paper?", 3 still unanswered, Keep
  working / Hand in) over the approved exam page, dimmed. Take the backdrop markup from
  `../question/laptop-exam.html` read-only; do not edit it.
- `mock-score-laptop.html`, `mock-score-ipad-port.html`: score dialog — 75 %, 15 right out of 20,
  in 23 min 41 s, 2 left blank counted as wrong; Dashboard / Go through the paper. Face icon per
  `examFinish` (75 = target).
- `results-laptop.html`, `results-ipad-port.html`, `results-light.html` (laptop, light theme):
  session result — 14 / 18, 4 waiting for review, 2 skipped, 23 minutes taken, Continue / Return
  home, "Wrong answers (4)" list = the four `resultsWrong` stems, Review wrong answers.

Warm
- `review-laptop.html`, `review-ipad-port.html`, `review-light.html` (laptop, light theme): review
  deck — the four stats (Due today 5, In the deck 9, Lucky guesses 2, Nearly retired 1), module
  filter chips (Pediatrics 5, ENT 4), Start 5 due / Whole deck (9) / Reset deck, then per module:
  group header with count and due, the topics button, "N due now" / "All N" chips, and one row per
  `deck` question (stem cut at 96 characters + "…", chapter name, "due now" or "in 3d"; two rows
  carry the lucky-guess target icon).
- `weak-laptop.html`, `weak-ipad-port.html`: weakest chapters — eyebrow "Where it hurts", title,
  the sub line, Drill button (specimen: 19 wrong across the 5 weakest), "Ranked" = five chapters
  (specimen scores 38, 46, 55, 62, 71 %; answered and wrong counts specimen, totals real),
  "Too early to tell" = the other two with "—".

## Design asks
- The score is the hero of the result and the score dialog: big, calm, readable at a glance; the
  number must never rely on colour alone to say good or bad (word or icon with it).
- Rows (wrong answers, deck rows, chapter rows) are easy targets: iPad >= 44 px tall, stems in
  one or two lines with a clean cut, never a wall. Due vs not-due and score bands are told apart
  by icon or word, never colour alone.
- iPad portrait must not squeeze: stats grid and length cards restack; dialogs fit 820 wide.
- Dialogs: one clear primary action (Egyptian blue), the other secondary; scrim over the page,
  no glass blur.
- Live code paints some colours inline (`var(--bad)`, `var(--ent)`, `var(--neuro)`, `accColor`,
  module `hex`). Replace them with token-file colours; module hues from the system tokens.

Keep every control and every piece of wording those functions draw. Add no features. If a control
looks redundant, keep it and say so in NOTES.md. Where the live app plays confetti or a Clepsydra
pose, draw NOTHING — list it in NOTES.md under "motion / figure, decided at build".

## Never
Emoji, people or figures drawn by you (never the Clepsydra), neon, purple, lens flare, glass blur,
letter-like art, radii other than 2/6/12, colour literals outside the token files and `svg/`, any
edit outside `screens/exam/`, anything that moves, decoration behind reading text, a chapter or
module name not read from `ref/sample-data.json`.

## Done when
All 14 pages exist; `check_exam.py` passes: every var() defined by the loaded token files, no
stray colours, text pairs >= 4.5:1 and controls >= 3:1 in dark and light for both families (table
in NOTES.md), every control and wording of each source function present on its page (list them),
every stem and name identical to `ref/sample-data.json`, no wrapped button labels (`white-space:
nowrap` or measured width), iPad targets >= 44 px. NOTES.md lists decisions and measured numbers.
