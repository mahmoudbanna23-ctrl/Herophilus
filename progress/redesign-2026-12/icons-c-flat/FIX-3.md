# Fix round 3 — ear and brain only

Read `FIX-2.md`, `NOTES.md` (Round 3) and `render/check-r3.md` (independent review: FAIL).
Attached: `render/home-r3.png`, `render/sails-r3-zoom.png`, `ref/old-C.png`.
The beam is already fixed by us (`svg/beam.svg`) — do NOT touch it. 30% and waves passed.

The signs are too small at 1x: the ear is ~12 px wide and reads as "C"/"6"; the brain reads as a
small cloud and its fold lines look like "S" and "2" (letter-like — breaks the hard rule).

1. **Enlarge the ships — mandatory this time.** Make all four ship drawings 25% larger on the page:
   `.ship img` 56 x 44 becomes 70 x 55 in `index.html` (keep each SVG's viewBox; adjust the
   per-ship `translateX` and positions so masts/hulls stay where old C has them and labels still
   sit under the ships). Also make the cream sail as large as the ship drawing allows, same on all four.
2. **Ear** (`svg/ship-ent.svg`): the sign spans the sail's full usable height. Fat dark bean,
   taller than wide, broader top; the C-groove cut-out at least 2.5 px wide on the page and
   opening toward the front; a tragus bump in front of the opening; full round lobe at the bottom.
3. **Brain** (`svg/ship-neuropsychiatry.svg`): at least 1.4 times wider than tall and filling the
   sail's width. Solid dark silhouette: 5 distinct round bumps along the top, a flat base, a small
   separate-looking circle (cerebellum) at the lower back, a short stem below it. ONE C-shaped
   fold line only, cut in sail colour. Nothing that looks like S, 2, @, 3 or any letter or digit.

Hard rules unchanged. Write only inside `icons-c-flat/`. Do not delete files, stop processes or
render. Append `## Round 4` to `NOTES.md`.
