# S4b — pilot-style kit + Session result (builder brief)

ROUTE-OK: Figma Starter cap is spent, so this is drawn outside Figma. Owner wants the work done as soon as possible, and a Claude builder can run in parallel while Codex takes ~45 min per job.

## Why this round exists
The owner rejected the r2 exam, theory and shell screens (`screens/exam`, `screens/theory`, `screens/shell`). All four faults were ticked: plain and empty, the screens don't match, cluttered layout, colours and type.
He then APPROVED one screen drawn in Figma: the pilot "S4 · Session result · pilot 1" (Figma frame 31:2). Every remaining screen copies that pilot's look. We cannot export a picture from Figma, so the spec below is measured off the Figma nodes. Treat it as exact.

## Write scope
Write only inside `progress/redesign-2026-12/screens/s4b/`. Read anything under `progress/redesign-2026-12/`. Never open `app/` and never open `Semester 8/`.

## Fonts
The files are in `progress/redesign-2026-12/system/fonts/` (the owner is downloading them): `GFSDidot-Regular.ttf`, `Literata.ttf` and `Literata-Italic.ttf` (variable, opsz+wght), and `Inter.ttf` (variable). In `kit.css`, load each with `@font-face` using a relative `url(../../system/fonts/...)`. Keep the fallbacks from `system/tokens.css`. If the files are missing when you render, say so in NOTES.md and do not stop.

## Pilot spec (frame 1440×900, marble palette)
- Colours: use `system/tokens.css` plus `screens/question/tokens-marble.css` (background #15181E, panel #1E232B, text #ECEAE4, muted text ≈ #BDC3CC, gold #CDA853, primary blue #4074AB). Use only variables in the CSS, never a loose hex.
- **Top bar**, 88 px tall, with 160 px side margins.
  - Left: "HEROPHILUS" in GFS Didot, about 26 px, letter-spaced.
  - Then the nav at x≈240: Home · Subjects · Mock exams · Review, in Inter 15 px, muted.
  - The active tab gets text-colour ink and a 1 px underline 32 px below. On the result screen, NO tab is active.
  - Right: a "Review due 38" outlined button, 48 px tall, radius 6.
- **Gold rule**: a 1 px gold hairline across the full content width at y=87, with a 12 px gold diamond at its centre.
- **Page title**: "Session result" in GFS Didot, about 40 px, at y≈128. Below it, a 1 px neutral hairline at y≈196.
- **Content band**: x 160–1280.
  - Left column: 360 wide.
  - Right column: one panel from x≈560 to 1280, fill panel colour, 1 px hairline border, radius 8, padding 32.
- **Left column**, top to bottom:
  - A 300 px medallion: a double gold ring (two concentric thin circles) with a flat, stylised gold laurel on both sides, open at the top. Draw it as `parts/laurel.svg`: flat shapes, no gradients, no emoji.
  - Inside the ring: the score "14 / 18" in GFS Didot, 72 px.
  - Caption in Literata 17 px, centred: "4 answers are waiting for review." with "2 skipped, still unanswered." on a new line.
  - "Continue": primary blue button, full column width, 48 tall, radius 6, Inter 15 white.
  - "Return home": the same size, outlined, with a hairline border.
  - "23 minutes taken": Inter 13, muted, centred.
- **Right panel**:
  - Heading "Wrong answers (4)" in Literata 22.
  - A numbered list with gold Literata numerals.
  - Each item's stem in Literata 16, clamped to 2 lines with an ellipsis.
  - Hairline separators between items.
  - Then an outlined "Review wrong answers" button, hugging its text.
- The text is real: take the 4 wrong stems from `screens/exam/ref/sample-data.json` (`resultsWrong`). Match them to the ids there and never invent a stem.

## Deliverables
1. `kit.css`. Shared by every S4b screen:
   - font faces, the top bar, the gold rule with its diamond, the page title and rule, the panel, the numbered list, primary and secondary buttons, the medallion slot;
   - a `.warm` body class that swaps the palette to `screens/subject/warm/tokens-warm.css` values. The structure stays identical and only the colours change.
2. `parts/laurel.svg`.
3. `results-laptop.html`: the pilot recreated exactly.
4. `NOTES.md`: what you built and every place you departed from this spec.

Check your own work with a script before you report. Confirm that no loose hex appears outside the token blocks, that every class used is defined, and that the file parses. Report in 10 lines or fewer. Do not render; the main chat renders with `page.ps1`.
