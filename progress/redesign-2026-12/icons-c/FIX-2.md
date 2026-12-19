# Fix round 2 — harbour drawings, style C

Read `BRIEF.md`, `FIX-1.md` and `NOTES.md`. Your round-2 SVGs were rendered by us:
`render/composition-r2.png` and `render/full-r2.png` (attached — look at them). Independent review:
**PASS WITH FIXES**. Fixed and must stay fixed: the five mastery levels now separate well, the grey
artifacts are gone, the composition fits, the eye, brain and growth-curve emblems read clearly.
Remaining, most important first:

1. **`ship-ent.svg` — the ear reads as a round blob with a question mark inside.** A "?" is a
   letter-like glyph and breaks the no-letters rule. Redraw as a recognisable ear: a C-shaped outer
   helix, open on the left, with a small inner curl (antihelix) and a short lobe — no closed circle,
   no hook that looks like "?". Same ink weight as the other emblems.
2. **Ship lighting (`ship-*.svg`)**: the sails are cream and the hulls gold now, but there is no
   visible warm-right / cool-left split and the rim is invisible at 84 px. Make the split obvious at
   display size: sail gradient from cool blue-grey (lower left) to pale warm gold (upper right), hull
   top lit warm on the right, and a rim of at least 1.5 px on the fire-facing edges.
3. **Tower tone (`pharos*.svg`)**: the lit face still reads as flat yellow. Widen the range across
   the face (deeper warm shadow on the left of each tier, brighter highlight right of centre),
   strengthen the contact shadows under each tier cornice, and soften the shadow-side outer edge.
   Keep the five-level progression exactly as it is now.
4. **`preview.html` composition**: ships are tiny and bunched on the left; the right half of the
   water is empty. Spread the four ships across the water, nearer the tower, still on the water bands.

Same hard rules as `BRIEF.md`. Write only inside `icons-c/`. Do not delete files or stop processes.
Append `## Round 3` to `NOTES.md` with what you changed per item.
