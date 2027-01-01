# Run: theory reader, round 1

Owner wants the redesign finished fast. This is the reading page for the study notes. You CAN
render: `powershell -NoProfile -File "D:/claude os/Medical school/Herophilus/progress/redesign-2026-12/page.ps1" <html abs path> <width> <viewport height> <out prefix>`
writes `<prefix>-view.png` + `<prefix>-partN.png`. Put renders in `screens/theory/render/`.
Look at every render yourself before you call it done.

Write grant (explicit, narrow): ONLY inside `progress/redesign-2026-12/screens/theory/`. Read-only:
`../question/`, `../subject/warm/`, `../../system/`. Never open `app/`; what you need is in `ref/`.
No git, network, deletes outside your own render files, process kills. Never touch
`screens/exam/` (another worker is building there right now).

## Read first
- `ref/theory.js`: `vTheory` (line 338-466) draws three levels: the Theory home (module cards),
  one module's lecture list, and one lecture open as a document; `bkInit`/`bkMeasure`/`bkPaint`/
  `bkTurn` (467-654) = the book reader, which lays the same lecture out as A4 pages you turn.
  `mdBlock`/`tableHTML`/`flowHTML`/`mdInline` (167-337) = how intro, sections, tables and flow
  charts in the notes are drawn.
- `ref/sample-theory.json`: REAL Pediatrics lecture `infection-rash`, display name
  "Maculopapular exanthems" (the same chapter as the approved question page). All text must come
  from this file through the build script.
- Approved look: `../question/render/r2-laptop-answered-view.png`, `../question/tokens-marble.css`,
  `../question/question.css`, `../../system/tokens.css`, `../../system/NOTES.md`.

## Palette and feel
Marble: load `../../system/tokens.css` then `../question/tokens-marble.css`. The student comes here
from the question page, so it must feel like the same place. CALM: no painting, no strip, nothing
that moves, no decoration behind text. At most the thin gold hairline with the small middle
diamond under the header, once.

Standing rule (owner, three complaints): the book reader is an A4 page and it must NOT be made
white. In dark theme the sheet is a lighter stone than the background, never paper white; in light
theme pale marble, never pure white.

## Make
`theory.css`, `build_theory.py` (writes every page from the JSON), `check_theory.py`, `NOTES.md`:
- `home-laptop.html` (1440x900): Theory home, four module cards (Pediatrics "N lectures written"
  real count 51 is in NOTES; use 51 for Pediatrics, specimen numbers for the other three and mark
  them specimen), no card art unless the approved pages already use it.
- `list-laptop.html`: Pediatrics lecture list.
- `doc-laptop.html`, `doc-ipad-port.html` (820x1180), `doc-light.html` (laptop light): the lecture
  open as one document: intro, sections with numbers, tables, any flow chart, the "test yourself"
  control and every button `vTheory` draws at this level, wording kept.
- `book-laptop.html`, `book-ipad-land.html` (1180x820): book reader, one A4 spread/page with the
  page-turn controls and page count.

Reading comfort decides: 60-72 characters a line, generous line height, tables readable (no
cramped cells, never wider than the page; long tables may scroll inside their box on iPad),
headings that let the eye find a section. iPad targets >= 44 px.

Keep every control and wording `vTheory` and the book reader draw. Add no features.

## Never
Emoji, figures or people drawn by you, neon, purple, lens flare, glass blur, radii other than
2/6/12, colour literals outside the token files, motion, a white reading page, edits outside
`screens/theory/`.

## Done when
All 7 pages exist and are rendered; `check_theory.py` passes: every var() defined, no stray
colours, text pairs >= 4.5:1 and controls >= 3:1 dark and light (table in NOTES.md), lecture text
identical to the JSON, no wrapped button labels, iPad targets >= 44 px. NOTES.md lists decisions.
Hard stop: wrap up by about 60 tool calls, reported honestly even if unfinished; write files as
you go.
