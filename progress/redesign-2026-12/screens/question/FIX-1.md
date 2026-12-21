# Question page — FIX-1 (round 2)

Owner 2026-12-21 picked a NEW PALETTE for the question page: "Marble and Egyptian blue" — cool dark
stone with strong Egyptian blue and a little gold; more striking, less warm. The warm subject page
keeps its brown; only the question page changes.

Write grant (explicit, narrow): ONLY inside `progress/redesign-2026-12/screens/question/`. Never open
`app/` or `app/data/`. Do NOT touch `../subject/` (lamps are handled by someone else this round) or
`../../system/`. No git, network, deletes, or process kills. You cannot render; source checks only.

## 1. Palette — new file `tokens-marble.css`
Loaded after `../../system/tokens.css` INSTEAD of `../subject/warm/tokens-warm.css`. Token VALUES only,
same token names, dark and light.
- Dark starting points (tune by measurement, not habit): background `#15181E` dark marble, cards
  `#1E232B`, text `#ECEAE4` marble white, accent Egyptian blue `#3A6EA5`, small gold `#CDA853`.
  Background must read as cool grey stone, not navy and not black. A barely-there cool veining is
  NOT wanted; flat colour only.
- Egyptian blue carries the primary actions (button fill, selected option edge, focus ring, progress).
  Gold shrinks to small accents only: the header hairline + diamond, the question number. Pick the
  text colour on the blue fill by measurement (>= 4.5:1, measured on the actual fill).
- Light theme: polished pale marble (cool off-white, not pure white, not cream), dark slate text,
  deeper Egyptian blue for actions; same logic.
- Right/wrong states and the four bank tags (Endpoint, House, Grade Gain, Self assessment) must stay
  distinct from each other AND from Egyptian blue, in both themes. House tag in particular must not
  collapse into the accent blue: move it if needed and record the move.
- All text pairs >= 4.5:1, controls >= 3:1, dark and light; table in NOTES.md.

## 2. Fixes from the round-1 review (`render/check-1.md`)
1. Laptop action card: "Skip →" wraps to two lines. No button label may wrap on any page; widen the
   card or reflow, do not shrink text below the system scale.
2. "Your answer · Wrong" / "Correct answer" markers wrap inside the options on laptop. Keep them on
   one line (move them to a line of their own under the option text, or give them room).
3. Raw chapter id "infection-rash" shows twice (reading head + foot tag). Use the display name
   "Maculopapular exanthems" (modules.js line 402; the first brief said "Rashes and fever", wrong, written from memory) — ponytail: hard-coded for the specimen; the build reads it from MODULES.
   Note that in NOTES.md.
4. Verdict line and the Explain control lack icons. Add small flat icons (stroke style matching the
   system board), never colour alone.
5. Figure is small at 216 px. Show it at a size a student can read the rash from: about 360-420 px
   wide on laptop and iPad landscape, full text-column width capped at 480 on iPad portrait; never
   wider than the text column. Keep `imgAlt`.

Keep every control, wording and the eight page files from round 1. Update `build_question.py`,
`question.css`, `check_question.py` (must check: no wrapped button labels by rule — `white-space:
nowrap` or measured width — and that tokens-marble.css defines every var used), `NOTES.md`.

## Never
Emoji, people drawn by you, neon, purple, lens flare, glass blur, letter-like art, radii other than
2/6/12, colour literals outside `tokens-marble.css` and `svg/`, painting, motion, decoration behind
reading text.

## Done when
`check_question.py` passes with the marble tokens; NOTES.md has the new contrast table, the tag hue
decisions, and the five fixes each marked done with where.
