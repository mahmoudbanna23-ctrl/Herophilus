# S3 — design system board (Herophilus redesign, Alexandria harbour look)

You are drawing the building blocks every later screen will use. Output is a static board, not app
code. Write ONLY inside this folder (`progress/redesign-2026-12/system/`). Do not delete files, stop
processes, use git or the network. Your sandbox cannot render — do source checks only.

## Read first
- `../icons-c-flat/index.html` and `../icons-c-flat/svg/` — the approved home screen (owner approved
  2026-12-19). Its colours, gold, serif headings and flat style are the source of truth.
- Attached `home-r4.png` — that home screen rendered at 1440 x 900.
- `../research-spec.md` — research decisions (fonts, colour, study-app patterns). Use it.
- `../../../style/*.md` — style rules, especially `never.md`.

## Owner rulings that bind this
- The painted harbour appears on the HOME screen only. Every other screen (subject page, question,
  mock exam, review, reading page, settings) is plain and calm: same palette and gold, NO painting,
  no busy texture. People study here for hours.
- Flat style. No emoji. No people or faces. No neon, purple, lens flare or glassy blur on cards.
  Must not look AI-made: no chirpy copy, one radius scale only.
- Laptop and iPad first, phones second.

## Fixed constraints from the app's rules
- Palette (dark): bg #12171C, surface #1B222A, text #ECE5D3, muted #A8A393, gold #CDA853,
  blue #6C9BC4. Derive any extra tones from these; add green/red only for correct/wrong answers,
  muted to sit in this palette.
- Radius scale is exactly 2 / 6 / 12 px. The home screen drifted (10, 5, 4 px) — show the
  corrected values and list the drift in NOTES.md.
- Three token families that must never merge: text colours (`--tx-*`), hairlines (`--line-*`),
  raised fills (`--fill-*`). Plus brand (`--gold`, `--blue`) and state colours.
- Light theme too: restate tokens only. Gold stays bright in light mode.
- Text placed on a brand colour (e.g. on the gold button) is chosen by MEASURED contrast (WCAG AA,
  4.5:1 body, 3:1 large text). Compute every text/background pair you use with a script and print
  the ratios on the board next to each swatch.
- Fonts: use what research-spec.md recommends (option A), but font files are not installed yet —
  write the font stack with local fallbacks (Georgia / 'Times New Roman' for serif, Arial /
  Helvetica for sans) and name the intended family in the CSS comment and on the board.
- Numbers on timers and counts: `font-variant-numeric: tabular-nums lining-nums`.

## Deliverables
1. `tokens.css` — all tokens as CSS custom properties: `:root` (dark) and
   `:root[data-theme="light"]`; colours, type scale (size / line-height / weight per step),
   spacing scale (4-based), radius, hairline widths, shadows (if any, subtle), motion durations
   and easing (short; with a `prefers-reduced-motion` block).
2. `index.html` — one long board, 1440 px wide, dark theme first, then the same components in light
   theme. Sections, in order:
   - Colour swatches with token names, hex and measured contrast ratios.
   - Type scale with sample lines (wordmark, page title, card title, body, small, number).
   - Spacing and radius rulers.
   - Buttons: primary (gold), secondary, quiet/text, danger; states default, hover, pressed,
     focus ring (visible, measured ≥3:1 against bg), disabled. Sizes for laptop and iPad touch
     (min 44 px tall on iPad).
   - Cards: subject card (as on home), continue card, chapter row (title, question count, progress,
     locked/empty greyed state).
   - Progress pieces: the gauge from home, a thin chapter bar, a ring or tally for a session.
   - Question pieces: question stem block, answer option in states default / hover / selected /
     correct / wrong / disabled-after-answer, explanation box, figure frame with caption, the
     question counter and timer.
   - Form bits: text input, search field, checkbox, toggle, segmented control, chip/tag
     (bank tags: Endpoint amber, House sky, Grade Gain pink, Self assessment — derive muted
     versions that fit this palette).
   - Overlays: modal, toast, tooltip.
   - Two small mini-frames showing the calm plain background with a card on it: laptop 1440 x 900
     scaled to 50%, and iPad 1180 x 820 scaled to 50%.
   Use only `tokens.css` variables in `index.html` styles. Label every component with its name.
3. `NOTES.md` — decisions, every contrast ratio computed, the home-screen drift list, anything you
   could not decide.

Checks before you finish: strict UTF-8, `<meta charset="utf-8">` first in head, every `var(--…)`
used in index.html is defined in tokens.css (script it), no non-palette colours outside the
derived set, the light theme block restates tokens only.
