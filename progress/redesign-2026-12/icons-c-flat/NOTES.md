# Style C ? flat harbour polish

Built for a fixed 1440 ? 900 canvas from the supplied 720 ? 450 reference. Open index.html locally; all assets use relative paths. No scripts, network resources, web fonts, or external links.

## Changes against old C

1. Lighthouse: retained the narrow stepped silhouette, cream left planes, blue right planes, gold lantern, small dark openings and restrained horizontal seams. Aligned the tier edges and standardized thin seam strokes. No new decorative detail or painted shading.
2. Ships: retained the tiny triangular sails, short mast, gold pennant and blue trapezoid hull. Rebuilt all four from one shared geometry with consistent edges.
3. Sail signs: added a filled ear silhouette with a lobe, tragus notch and enclosed inner-fold cutout; an almond eye with iris; a brain outline; and a rising growth curve. All use the background ink colour. No text or numeric glyphs occur in SVG drawings. Labels remain HTML outside drawings.
4. Light: kept the large beam pointing down and left, with its original approximate reach. A continuous gold gradient and a light edge blur replace a hard beam edge; a radial transparent gold gradient softens the lantern glow. No glow applied to the ships or tower blocks.
5. Screen: reconstructed the header, mastery panel, four water lanes, subject labels, four subject cards and continue card, with the supplied harbour painting behind them. Reference text, question counts, percentages and review counts are transcribed into HTML.
6. Gauges and small ship marks: reconstructed as flat SVG assets. gauge.svg is the ENT 48% gauge; the other three named gauge files preserve their respective progress values.

## Matching limits and human review

- No rendering or screenshot comparison was attempted, as requested. Geometry, positioning and asset references were checked in source only. Visual matching and sail-sign legibility await owner review at 1440 ? 900 and at half size.
- Old C appears to use a classical, high-contrast serif similar to Georgia for subject titles and the mastery figure, with a spaced Roman serif wordmark. The exact original font cannot be identified from this reference alone. This version uses local Georgia / Times New Roman and Arial / Helvetica system fallbacks; metrics may differ by machine.
- Layout and drawing coordinates are reconstructed from the half-size image, so exact original paths, translucency, font metrics and painting crop cannot be recovered. The background uses a centered cover crop with a light dark overlay.
- This is a static visual handoff. Navigation, review and continue buttons have no actions. The canvas remains fixed at the requested size; smaller windows scroll.
- SVGs are self-contained and use viewBox coordinates for later Figma import. The beam uses SVG gradients and a Gaussian blur; Figma may handle that effect differently.

## Assets

- svg/lighthouse.svg
- svg/beam.svg (includes the lantern glow, aligned to the panel)
- svg/ship-ent.svg
- svg/ship-ophthalmology.svg
- svg/ship-neuropsychiatry.svg
- svg/ship-pediatrics.svg
- svg/ship-mark.svg
- svg/waves.svg (one repeatable lane edge)
- svg/gauge.svg
- svg/gauge-ophthalmology.svg
- svg/gauge-neuropsychiatry.svg
- svg/gauge-pediatrics.svg


## Round 2

1. Encoding: kept UTF-8 as the first head element and saved index.html explicitly as UTF-8. Replaced the literal question marks in the Continue separators and document title with &middot;. The HTML source has no non-ASCII characters or remaining question marks; the entities produce the intended middle dots.
2. Sail signs: slightly widened the cream triangular sails without changing the hulls, masts or overall ship boxes. Removed the old 0.8-scale symbol groups. ENT now uses a tall solid silhouette with a broad rounded top, bottom lobe, front notch and a single cream inner fold. The brain has distinct lobes, a short stem and restrained cream folds. The eye is a larger almond with a solid iris. The growth sign has a baseline, upright axis and a 2.4 px rising curve (axes 2 px at the 56 x 44 display size). index.html references these standalone assets directly; there were no inline SVG copies to synchronize.
3. Beam: restored the reference-derived apex to panel coordinates (470, 166), with left endpoints (0, 286) and (0, 446). Kept the gold gradient brightness, whose interior pixel samples were already close to old C, and the soft 1.8 px edge. Retained the smooth lantern glow. Exact visual equivalence cannot be established from source checks and awaits the next owner render.
4. Reference details: added gold glow dots to all four gauge assets; reduced the wordmark to 22 px and card titles to 24 px; made 30% upright; reduced ship labels to 11 px with smaller padding. Removed the additional 20% dark overlay over the harbour painting. Increased the water base blue opacity to 18%, while softening the thin wave-band fill and cream edge to approach old C's lighter water and less pronounced stripes.
5. Checks: decoded HTML and SVG files as strict UTF-8, parsed every standalone SVG as XML, checked local image paths, checked the charset position and middle-dot entities, and checked that all four revised ship files are referenced by the page. These are source checks only, not visual approval. No rendering was attempted, per BRIEF.md. Sign recognition, exact reference matching and final appearance remain subject to human review.


## Round 3

1. ENT: replaced the hook-shaped sign with a broad filled kidney silhouette and a full rounded lower lobe. The open cream inner groove is 2 px at the unchanged 56 x 44 display size; a separate rounded tragus sits in front of its opening. No thin lower tail. Recognition still needs human review at display size.
2. Neuropsychiatry: replaced the compact blob with a wider side-view silhouette, five rounded upper lobes, a near-level underside, a lower-back cerebellum and a short stem. Two curved cream folds replace the upright internal marks. The main brain spans about 20 px horizontally and 12 px vertically, with the stem below. All four ships retain identical sail geometry and their existing 56 x 44 display size.
3. Beam: sampled the existing old-C PNG with Pillow, without rendering. At reference x=120 the visible beam edges are approximately y=184 and y=233; at x=200 they are approximately y=162 and y=185. Interior samples near the lantern include RGB (100,89,55) at (245,153) and (109,95,57) at (250,151); these include the underlying panel and glow. Kept the panel-space apex (470,166), lifted left endpoints from (0,286)/(0,446) to (0,280)/(0,434) for the requested slightly flatter direction, and changed the fade to horizontal with lantern-end opacity 0.48 instead of 0.42. The new centreline is approximately 22.1 degrees below horizontal toward the left, versus 23.1 degrees previously. Retained the 1.8 px soft edge and existing smooth radial lantern glow. This is an approximate reference-informed adjustment, not an exact pixel match.
4. Small polish: reduced the mastery figure from 68 px to 60 px and requested lining numerals with font-variant-numeric:lining-nums. Actual numeral support depends on the installed serif font. Reduced wave hairline opacity from 0.50 to 0.24 while preserving the water fill and lane positions.
5. Source checks passed: strict UTF-8 decoding, standalone SVG XML parsing, allowed SVG palette, no SVG text elements, existing local image references, shared ship viewBoxes and the score CSS declarations. No rendering, network use, git commands, file deletion or process stopping. Final appearance, numeral metrics and sign legibility await the owner render and human check.


## Round 4

1. All four ship images now display at 70 x 55 px, exactly 25% larger, retaining their 0 0 56 44 viewBoxes. Raised each figure by 10.25 px to retain the hull bottom at SVG y=41 on its existing lane. Added 2.25 px to horizontal image offsets to compensate for the mast moving under centred scaling; ENT also moves 5 px left to compensate for its wider figure box. Labels remain below the drawings, approximately 0.75 px lower than before. Positioning is source-derived against the existing reference-based layout, awaiting visual review.
2. All four cream sails share the expanded triangle M20 3 53 32H20Z, reaching the right deck edge and ending just above the deck. Eye and growth signs are unchanged; they scale with their ships.
3. ENT: extended the dark bean from near the pennant to just above the deck, with a broader upper body, a full rounded lower lobe and a front tragus. The single open cream groove is 2.2 SVG units, or 2.75 px at the new page size. The outer sign spans roughly 17 x 28 px on the page; exact perceived bounds and recognition need human checking.
4. Neuropsychiatry: replaced the old two folds with one cream C-shaped curve inside a broad solid silhouette. Five upper bumps descend with the triangular sail edge, with a flat main base, a cream-separated lower-back cerebellum circle and a short stem. The complete dark sign fits within approximately 27 x 18 SVG units (about 34 x 22.5 page pixels), wider than the requested 1.4:1 ratio. These are source geometry estimates, not a visual legibility verdict.
5. Source checks: revised SVG XML parses, shared sail paths and original viewBoxes are present, colours stay in the supplied palette, no SVG text/image/filter elements were added, and local HTML image references exist. Beam and waves have identical before/after SHA-256 values; the 30% CSS is unchanged. No render, network, git, deletion or process stopping was performed. Ear/brain recognition, absence of perceived letter shapes and final placement await the owner's render and human check.
