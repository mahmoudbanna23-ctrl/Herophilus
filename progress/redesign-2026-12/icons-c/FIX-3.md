# Fix round 3 — owner's own words: "fix the ear and make the lighthouse glow more"

Read `BRIEF.md` and `NOTES.md`. Current renders attached: `render/composition-r3.png`,
`render/full-r3.png`. Everything else is approved as is — change ONLY these two things.

## 1. The ear (`ship-ent.svg`)
Two line-drawn attempts failed: one read as a "?", the next as a spiral or "@". Stop drawing it as a
line. Draw it as a **solid filled silhouette** of a human outer ear seen from the side (right ear,
facing left), in the same dark ink as the other emblems, filling most of the sail face:
- outer shape: a tall rounded ear outline, wider at the top, narrowing to a soft rounded lobe at
  the bottom; the front (left) edge has the small notch of the tragus;
- inside, cut out in the sail colour: the curved antihelix fold (a "Y"-ish groove following the
  rim) and the bowl of the concha leading to the canal near the front;
- it must read as an EAR at 84 x 66 display size and must not resemble any letter, digit or symbol
  ("?", "@", "e", "6", "9", "C"). Check the silhouette against that list.

## 2. Lighthouse glow (`pharos-lit-1..4.svg`, `pharos.svg`)
The owner wants it to glow more. Keep the five-level progression, scale the glow with level, level 4
(= `pharos.svg`) strongest:
- a larger, brighter warm radial halo around the lantern (fire #E9B866 core to #CDA853 to
  transparent), reaching well beyond the tower's width at level 4;
- a brighter flame with a near-white warm core;
- warm light spilling down the tower: the lit courses and the fire-facing edges get a soft warm
  bloom, openings/windows on lit tiers glow;
- a soft warm glow pool at the base of the tower where it meets the quay.
Warm gold only — no white-blue, no neon, no purple, no lens flare or star spikes. Keep the SVG
self-contained (filters such as feGaussianBlur are fine). If the halo needs space beyond 120 x 340,
enlarge the viewBox evenly and say the new size in NOTES.

Also update `preview.html` if sizes change. Write only inside `icons-c/`. Do not delete files or
stop processes. Append `## Round 4` to `NOTES.md`.
