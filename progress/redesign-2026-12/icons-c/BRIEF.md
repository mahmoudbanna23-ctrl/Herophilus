# Brief — harbour drawings, style C "game icons with light", quality pass

You are drawing the vector drawings for one screen of Herophilus, a medical-exam study app being
redesigned in an ancient-Alexandria look. Direction chosen by the owner: "Pharos at Night" — a dark
night harbour painting (`ref/harbour-painting.png`) behind the app. Style chosen: **C, game icons
with light**. The first attempt is `ref/current-C.png` (the home screen, half size). The owner said:
"C, but I think the quality needs elevation." Your job is that elevation.

## What to make (all in `svg/`, one file each, clean hand-written SVG, no raster inside)

| File | What | Display size on screen (px) |
|---|---|---|
| `pharos.svg` | The Pharos lighthouse of Alexandria: three tiers (square base, octagonal middle, round top), lantern with fire at the summit | 120 x 340 (may grow to 150 x 420 if it reads better — say so) |
| `pharos-lit-0.svg` … `pharos-lit-4.svg` | Same lighthouse at five mastery levels: unlit (0) to fully lit (4). The light rises from the base: more courses glow warm as mastery grows. | same |
| `ship-ent.svg`, `ship-ophtho.svg`, `ship-neuro.svg`, `ship-peds.svg` | One Greek merchant ship (side view, bow right, furled square sail, curved hull, steering oar). These four are the subject signs: same ship, each sail carries a simple emblem — ENT: a stylised ear spiral; Ophthalmology: an eye (almond + iris, no face); Neuropsychiatry: a stylised brain outline; Pediatrics: a rising growth curve. No letters. | 56 x 44 now; propose a better size (e.g. 84 x 66) if detail needs it |
| `ship-mini.svg` | Tiny ship mark for list rows | 22 x 17 — must stay legible at that size: simplify, do not shrink the big ship |
| `wave-rule.svg` | Horizontal ornamental wave line under the top bar (Greek running-wave) | 1312 x 16, tileable |
| `gauge.svg` | A progress bar "light track": dark channel + lit fill with a warm leading edge. Show it at 41% filled. | 418 x 6 (may go to 418 x 8) |

## What "elevated" means here — the quality bar

Premium strategy-game menu icons (the look of a high-end historical strategy game's city/building
icons), translated into clean vector:
- **Form first:** correct, confident silhouettes; real proportions of a Hellenistic lighthouse and
  merchant ship; no wobbly or lumpy shapes. Silhouette must read at display size.
- **Light from one source:** the lighthouse fire, upper right of the ships / at the top of the
  tower. Every object has a lit face, a mid tone, a shadow face, a thin rim light on the edge facing
  the fire, and soft contact shadow / ambient occlusion where parts meet.
- **Material:** limestone tower with masonry courses and subtle tone variation; oiled dark wood
  hull with planking lines; linen sail with soft folds. Done with layered shapes and linear/radial
  gradients, not noise.
- **Restraint:** no neon, no purple, no lens flare, no heavy outer glow. Warm halo only on the
  lantern and on lit courses. Must sit calmly on the dark painting, not shout over it.
- **Pixel care:** at display size, edges land on whole pixels where possible; strokes ≥ 1 px.
- Palette (use these, plus tints/shades of them): bg #12171C, surface #1B222A, text #ECE5D3,
  muted #A8A393, gold #CDA853, blue #6C9BC4. Fire may run from #CDA853 to a warmer #E9B866.

## Hard rules
- No people, faces or figures. No text or letters. No emoji.
- Do not copy any existing game's art; this is original.
- Write only inside this folder (`icons-c/`). Do not touch anything else in the repo.

## Also make
- `preview.html`: a single page that shows (1) every SVG at display size on the harbour painting
  (`ref/harbour-painting.png` as the page background, 1440 x 900 area, the lighthouse and ships
  placed roughly where `ref/current-C.png` has them), and (2) a second section with every SVG at
  4x on #12171C for inspection. Plain HTML/CSS, no scripts, no external links.
- `NOTES.md`: what you changed versus `current-C.png` and why, any size changes you propose, and
  anything you could not do.

Look at both reference images before drawing. Look at your own work if you can render it; if you
cannot render, say so in NOTES.md.
