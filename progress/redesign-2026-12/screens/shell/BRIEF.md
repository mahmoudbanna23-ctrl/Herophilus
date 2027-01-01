# Run: S4 batch 3 — entrance, profiles, the last lists, the small pop-ups (round 1)

Owner wants the redesign finished fast: this is the last batch of screens. You cannot render; do
source checks only. If a number or name is missing, use a specimen value, mark it "specimen" in
NOTES.md and carry on — do not stop.

Write grant (explicit, narrow): ONLY inside `progress/redesign-2026-12/screens/shell/`. Read-only:
`../question/`, `../exam/`, `../subject/warm/`, `../../system/`, `../../icons-c-flat/`. Never open
`app/`; everything you need is copied into `ref/`. Never touch `../theory/` (another worker is
building there now). No git, network, deletes, or process kills.

## Sources (all in `ref/`)
- `gate.js`: `gateChrome` 552, `showGate` 565, `gateSignInStep` 587 (NOTE: it detects `file:` and
  swaps the button order, because Google sign-in cannot work from a file — show the normal online
  order, and say in NOTES how the swap looks), `gateProfileStep` 625, `editProfile` 820,
  `manageProfiles` 921, `avHTML`/`avFrame` 507-551. Avatars: `ref/av/*.jpg` (3 copied; they are
  the app's own portrait images — use them as they are, draw no faces).
- `theory.js`: `termChips` 60, `gateTermStep` 95, `showTermPicker` 107, `vEmptyTerm` 137 —
  choosing year and semester.
- `quiz.js`: `vFlagged` 1202 (flagged list), `offerMockResume` 45 (saved paper dialog),
  `openReport` 781 + `pickReportKind`/`reportText` (report a fault in a question), `openJump` 851
  (jump to question sheet), `vCase` 213 (free-text case question).
- `sessions.js`: `vSession` 41 (study session), `vSchedule` 142 (study plan), `vMoved` 391.
- `utils.js` `toast`, `boot.js` `showModal`; `storage.js` line 20+ for the schedule shape.
- Real names/stems: `../exam/ref/sample-data.json` and `../question/ref/sample-question.json`.

## Palettes (same rule as the approved pages)
- Entrance (sign-in, profile pick, profile editor, manage profiles, term picker): match the
  approved home (`../../icons-c-flat/index.html` and its render) and `../../system/`; it may use
  the home's look, but no new painting is made in this run.
- Lists (flagged, study session, study plan, moved, empty term): WARM — `../../system/tokens.css`
  then `../subject/warm/tokens-warm.css`, no painted strip.
- Answer family and pop-ups over it (case question, jump sheet, report, saved-paper dialog,
  toast): MARBLE — `../../system/tokens.css` then `../question/tokens-marble.css`; pop-ups sit over
  the approved `../question/laptop-unanswered.html` backdrop (read-only), dimmed, no glass blur.

## Make
`shell.css`, `build_shell.py`, `check_shell.py`, `NOTES.md`, and pages, laptop 1440 unless marked
`ipad-port` (820x1180):
- `gate-signin-laptop.html`, `gate-signin-ipad-port.html`, `gate-profiles-laptop.html` (3
  profiles + Add profile + Manage profiles), `profile-edit-laptop.html`, `term-picker-laptop.html`
- `flagged-laptop.html`, `session-laptop.html`, `schedule-laptop.html`, `schedule-ipad-port.html`,
  `moved-laptop.html`, `empty-term-laptop.html`
- `case-laptop.html`, `case-ipad-port.html` (one real case if `sample-question.json` has none:
  specimen vignette marked specimen — but never invent clinical facts: use a neutral placeholder
  text block labelled "specimen text")
- `jump-laptop.html`, `report-laptop.html`, `mock-resume-laptop.html`, `toast-laptop.html`
- `light-gate-signin-laptop.html`, `light-schedule-laptop.html` (light theme)

Keep every control and every piece of wording those functions draw. Add no features. Redundant
control: keep it, say so in NOTES. Stacking order stays: figure 150, gate 200, confetti 250,
modal 300, toast 400.

## Never
Emoji, faces or figures drawn by you (never the Clepsydra — where the live app shows her, draw
nothing and list the spot in NOTES under "motion / figure, decided at build"), neon, purple, lens
flare, glass blur, letter-like art, radii other than 2/6/12, colour literals outside token files
and `svg/`, any edit outside `screens/shell/`, motion, decoration behind reading text.

## Done when
All 20 pages exist; `check_shell.py` passes: every var() defined by the loaded token files, no stray
colours, text pairs >= 4.5:1 and controls >= 3:1 dark and light (table in NOTES.md), every control
and wording of each source function present on its page (list them), no wrapped button labels,
iPad targets >= 44 px. NOTES.md lists decisions and specimen values.
