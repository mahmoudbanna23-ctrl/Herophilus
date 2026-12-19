# Fix round 1 — harbour drawings, style C

Read `BRIEF.md` (the original job) and `NOTES.md` (your previous round). Your SVGs in `svg/` were
rendered by us with headless Chrome (you could not render): `render/composition.png` and
`render/full.png` are attached — look at them. An independent reviewer judged the round
**PASS WITH FIXES**: clearly better than `ref/current-C.png` (stone courses, lit/shadow faces, rim
light, lantern halo, real hulls, running wave, gauge all good). Fix these, most important first,
editing the existing files in place (and `build-assets.py` if you generate from it):

1. **Ship emblems unreadable at display size** (`ship-ent/ophtho/neuro/peds.svg`): ear and eye not
   recognisable, brain is a smudge, growth curve reads as a stray diagonal. Make each emblem larger
   (fill most of the sail face), bolder (thicker strokes), dark ink on a lighter, warmer linen sail.
   Simplify each emblem to its most iconic form so it reads at 84 x 66.
2. **Ships not lit by the fire**: sails look grey and dim. Add warm light on the fire-facing side
   (upper right) of sail, mast and hull top, with a thin warm rim; keep the shadow side cool blue.
3. **Mastery levels 3, 4 and `pharos.svg` look nearly identical**: lit-3 must leave the top tier and
   lantern area visibly dimmer; lit-4 (and `pharos.svg`) alone has the lit upper tower and the
   strongest lantern glow. All five levels must be distinguishable at 120 x 340.
4. **Artifacts on `pharos-lit-0/1.svg`**: translucent grey rectangles on the tower face (around
   x 110–165 and y 380 and 625 in the 4x render) read as glitches, not tone. Remove or blend them.
5. **Pharos tonal range flat, edges hard** (`pharos.svg` and all levels): stronger gradient across
   the lit face, soft ambient occlusion where tiers meet, slightly softened outer edge on the shadow
   side.
6. **`preview.html`**: in the composition, put the ships ON the harbour water (positions as in
   `ref/current-C.png`), not floating; no solid black chips behind labels; nothing cropped inside
   the 1440 x 900 area.

Same hard rules as `BRIEF.md`. Write only inside `icons-c/`. Do not try to delete files or stop
processes. Append a `## Round 2` section to `NOTES.md` listing what you changed per item.
