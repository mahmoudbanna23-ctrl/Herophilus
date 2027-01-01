# Exam screens — FIX-1 (round 2)

Same grant and rules as `BRIEF.md`: write only inside `screens/exam/`; never `app/`,
`screens/theory/`, `screens/shell/`; no git. Fixes from `render/check-1.md`:

1. Review deck ENT rows show raw `**bold**` marks: run stems through the same inline-markdown
   rule the app uses (`mdInline`, see `ref/quiz.js`) before cutting at 96 chars; never cut inside
   a mark. Check: no `**` in any page.
2. Hand-in and score backdrops: the dimmed exam page reads "13 unanswered" while the dialog says 3
   (hand-in) / 2 blank (score). Make the backdrop agree with its dialog. Top bar active tab on
   these pages = the mock exam item, not "Subjects".
3. Mock setup: double spaces in "20 of  35  chapters · 1 of  2  sources ›" — single spaces.
4. Weakest chapters: score bands shown by number only; add a word or small icon per band (e.g. the
   live colour bands of `accColor` turned into a word), never colour alone.
5. Module icons and module colours missing from the module chips and the deck group headers: add
   them (system tokens' module hues; icons from the approved home / system board).
6. Deck rows: "due now" and "in 3d" tags look identical — give due-now a distinct treatment (icon
   + weight), not colour alone.
7. Mock setup: restore the icon on each length card (live draws `clepsydra` / `target` icons — use a
   plain hourglass-style stroke icon, never a drawing of the Clepsydra figure); module cards mostly
   empty — tighten them so they don't read as blank boxes.
8. Warm row borders brighter than the approved subject cards: match `../subject/warm/warm.css`.
9. NOTES.md: update (drill is 24 = sum of ranked rows).

Re-run `check_exam.py` (extend: no `**`, backdrop counts match dialog), re-render every page as
`render/r2-<page>` with `powershell -NoProfile -ExecutionPolicy Bypass -File "D:/claude os/Medical school/Herophilus/progress/redesign-2026-12/page.ps1" <html> <w> <vh> <prefix>`
(laptop 1440x900, ipad-port 820x1180) — or, if that is refused, copy `../theory/render.py`'s
approach into this folder. Look at each render. Wrap up by ~50 tool calls.
