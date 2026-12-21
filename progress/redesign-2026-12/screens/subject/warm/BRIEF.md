# Subject page — warm version (round 3)

The owner said of the current page: "feels so plain and cold", and approved four changes below
(2026-12-20). Draw the warm version beside the old one; the old one stays untouched for comparison.

Write ONLY inside `progress/redesign-2026-12/screens/subject/warm/`. This brief is your explicit
write grant for that folder. Never open `app/data/`. No git, network, deletes, or process kills.
You cannot render; do source checks only.

## Read first
- `../build_subject.py`, `../subject.css`, `../NOTES.md`, `../render/r2-laptop-view.png` (the plain page)
- `../../../system/tokens.css` (approved tokens), `../../../icons-c-flat/render/home-r4.png` (approved
  home: painted backdrop + flat art + gold hairline with a small diamond in its middle)
- `art/harbour-dusk.png` — the painted strip (look at it before placing anything over it)
- `../../../icons-c-flat/svg/ship-pediatrics.svg` — source of the growth-curve sign

## Make
`tokens-warm.css` (loaded after `../../../system/tokens.css`; restates token VALUES only, dark and
light), `warm.css`, `build_warm.py` (may import/copy the old builder; same data, same numbers),
`laptop.html` (1440), `ipad-landscape.html` (1180x820), `ipad-portrait.html` (820x1180),
`svg/` for drawings, `check_warm.py`, `NOTES.md`.
Keep every feature, label and number of the round-2 page. Add no features.

1. **Painted strip.** Full-bleed band at the top behind header, back buttons and title block, about
   400 px tall on laptop, fading into the page colour at its lower edge with no visible seam. Ship
   and quay stay visible on the right. Text stays on the dark left part; put a warm dark scrim
   under any text that crosses the picture and keep >= 4.5:1 against the brightest pixel under it
   (measure from the PNG with a script). Portrait needs its own crop (`object-position`) and height:
   the ship must not be cut or covered. Move the progress number/bar if it would cover the ship.
2. **Warm colours.** Replace the blue-grey dark background with a warm lamp-lit dark brown
   (start near #1A1410, card near #261D16; tune by eye for a rich brown, not mud or black). Hairlines
   and hover fills shift warm too. More gold: the number, chapter counts that matter, section lines,
   the header hairline with its middle diamond like home. Blue stays as a small accent. Gold fills
   stay for primary buttons only, so they still stand out. Keep bank tag hues distinct.
   Light theme: warm papyrus, same logic. Measure all text pairs >= 4.5:1, controls >= 3:1; dark
   muted text must reach >= 5:1 on every bank tag.
3. **Chapters that light up.** Draw a small flat Greek oil lamp (side view: low clay bowl, spout,
   ring handle) as SVG, 3 states: new = unlit clay outline; started = small flame, lamp half filled
   with gold; finished = full flame, gold lamp, soft flat halo (two flat rings, no blur). ~36 px, at
   the start of each chapter row, replacing nothing: the count, bar and text stay (state never by
   colour alone). Must read at 36 px and must not resemble a teapot, a letter or a genie lamp.
   Finished rows get a slightly warmer fill. Empty chapters show no lamp, only the greyed row.
   Add a small legend line under "Chapters": New / Started / Finished with the three lamps.
4. **Subject sign + Greek lines.** Growth curve as a large round gold-line medallion (~88 px) to the
   left of "Pediatrics". Between chapter groups one thin single-weight Greek key (meander) line,
   correctly repeating with no broken joins, low contrast gold. One under each Paper heading plus
   simple hairlines between groups is enough; do not fence every row.

Also fix from the last review: single-chapter groups keep their group number and the same
vertical gaps as the others.

## Never
Emoji, people, faces, neon, purple, lens flare, glass blur, letters or letter-like shapes in art,
radii other than 2/6/12 (circles allowed for the medallion), colour literals outside
`tokens-warm.css` and `svg/`, `../../../system/` edits, anything that moves (motion comes at build
time; list where it would go in NOTES.md). No decoration behind chapter text.

## Done when
All files exist, `check_warm.py` passes (every var() defined, no stray colours, contrast table,
same chapter ids/counts as `../source-checks.json`, iPad targets >= 44 px), NOTES.md lists measured
contrast and decisions.

## The picture, as made
2172x724. Ship spans x 1215-1495, y 215-470; the Pharos x 1575-1675, y 210-320; nearest lamp
x 1995-2085, y 375-485. Left 45% is dark and quiet. Show it wide enough that ship, Pharos and the
quay lamps are all visible on laptop; its own palette (umber, terracotta, old gold) sets the tone
for the page colours.
