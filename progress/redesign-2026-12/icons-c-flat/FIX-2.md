# Fix round 2 — flat C polish

Read `BRIEF.md`, `FIX-1.md` and `NOTES.md`. Attached: `render/home-r2.png` (your round-2 page,
rendered 1440 x 900), `render/sails-r2-zoom.png` (the four sails at 4x), `ref/old-C.png` (the
look the owner chose). Independent review of round 2: **PASS WITH FIXES**. Encoding, eye, gauge
dots, sizes, labels and painting visibility are fixed. The owner asked for these three, in order:

1. **Ear sign** (`svg/ship-ent.svg`). At 1x it still reads as "?" or "f": the shape is a hook with
   a thin tail. Redraw it as a FAT side-view ear with no thin tail anywhere:
   - one solid dark bean / kidney silhouette, taller than wide, wider at the top, the bottom lobe
     a full round end (not a tail);
   - a C-shaped groove cut out in sail colour, opening toward the front edge, stroke at least
     2 px at the 56 x 44 display size;
   - a small rounded bump (tragus) just in front of the groove's opening.
   It must fill most of the sail's height and must not resemble ?, f, 9, P, 6, C, e, @.
2. **Brain sign** (`svg/ship-neuropsychiatry.svg`). It reads as a blob or "@" and is small. Redraw
   as a side-view brain: clearly WIDER than tall, a bumpy top made of 4-5 distinct rounded lobes, a
   flat-ish underside, a small round cerebellum bump at the lower back and a short stem below it,
   one or two curved fold lines cut in sail colour. Make it as large as the sail allows.
   You may enlarge all four sails (and the whole ship drawings) by up to 20% to fit the signs,
   keeping the ships' flat style and proportions and keeping the same sail size on all four ships.
3. **Beam** (`svg/beam.svg`). Compared with old C it is dimmer close to the lantern and tilts down
   more steeply. Measure old C in `ref/old-C.png`: match its angle (flatter, closer to horizontal)
   and its brightness at the lantern end, fading toward the left as old C does. Keep only the soft
   edge and the smooth lantern glow.

Also, if quick: "30%" in `index.html` uses old-style (dropping) numerals and is larger than old C —
make it lining numerals (`font-variant-numeric: lining-nums`) at old C's size; the thin wave
hairlines (`svg/waves.svg`) are more visible than old C's — soften them.

Same hard rules: flat style only, palette only, no letters or letter-like glyphs in drawings, no
people or faces, no neon or lens flare. Write only inside `icons-c-flat/`. Do not delete files or
stop processes. Do not render (your sandbox cannot). Append `## Round 3` to `NOTES.md`.
