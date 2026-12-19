# Harbour drawings — C quality pass

## Delivered
13 self-contained hand-authored SVGs and preview.html. build-assets.py preserves the shared geometry and regenerates the exports. No raster content, lettering, scripts or external assets inside the SVGs.

## Changes versus current-C.png
- Broader tapered square tower base, chamfered octagonal middle, cylindrical upper tier and open fire lantern replace the narrow striped silhouette. Cornices, recessed openings and masonry courses distinguish the architecture.
- Limestone uses graded planes, sparse stone variation, contact seams and thin warm rims. A restrained lantern halo replaces the large triangular spotlight.
- Mastery levels share identical geometry. Warm courses rise through the lower base, full base, middle and upper stonework. Level 0 has no fire or warm course overlay. pharos.svg equals level 4. Mastery warmth is symbolic rather than a physical lighting simulation.
- Merchant ships have curved wooden hulls, planking, raised ends, rigging and stern steering oars, with the bow pointing right. Light comes from above right. Linen is gathered at the yard with a central hanging fold broad enough for each emblem, rather than a deployed triangular sail.
- The ear spiral, almond-and-iris eye, brain outline and rising curve share dark ink and consistent strokes. No letters or human figures.
- The mini ship is separately simplified, not a reduced detailed ship.
- The wave pattern repeats every 32 px; 1312 px holds 41 complete repeats. The gauge fill ends at x=171.38, exactly 41% of its nominal width.

## Sizes
- Tower: retain 120 × 340.
- Subject ships: propose 84 × 66 instead of 56 × 44 for emblem and linen detail.
- Mini ship: retain 22 × 17.
- Wave rule: retain 1312 × 16.
- Gauge: propose 418 × 8 instead of 418 × 6 for a clearer channel and leading edge.

## Preview and limitations
The preview starts with a fixed 1440 × 900 harbour composition, then shows the complete display-size inventory on the same painting, followed by every SVG at exact 4× on #12171C. Wide enlarged ornaments scroll horizontally. HTML labels are inspection aids. Sample row tracks all show 41%.

Both supplied references were reviewed in the conversation before drawing. All 13 SVGs parsed as XML; element checks found no image, text, script or foreignObject elements. These structural checks do not establish visual quality.

Local visual inspection could not be completed. Headless Edge failed to produce a screenshot, reporting GPU initialization failure; the subsequent rendering attempt also produced no image during the check. Small-size emblem recognition, optical balance and browser gradient appearance remain for human review in preview.html.

Temporary .render-profile directories may remain from the rendering attempts. Automatic approval review rejected the combined cleanup command, which included stopping the task's Edge processes and deleting its render profiles; the stated reason was blocked by policy. No permission escalation was attempted.


## Round 2

1. **Readable subject emblems:** enlarged the hanging linen face from about 22 ? 18 to 33 ? 28 px. Expanded the ear, almond eye, paired brain lobes and rising curve to fill it; ink is now dark blue charcoal with 2.2 px rounded strokes. The growth curve has a small chart baseline and upright axis so it no longer stands alone as a diagonal. Kept the gathered square sail and 84 ? 66 ship size.
2. **Fire-facing ship light:** warmer, lighter linen grades from cool blue shadow at lower left to pale gold at upper right. Added a pale gold sail rim, brighter hull gunwale and warmer top plank shading; retained the gold right mast edge and cool blue lower hull.
3. **Mastery separation:** light now reaches the lower base at level 1, complete base at 2, complete middle tier at 3 and upper tier at 4. Levels 0?3 have a cool dimming wash following the upper stonework and roof silhouette. Fire/halo opacity progresses through 28%, 40%, 50%, 100% for levels 1?4; level 0 has no fire. Only level 4 and identical pharos.svg have full upper-tier warmth and maximum lantern glow.
4. **Rectangular artifacts:** removed the three isolated translucent stone-variation patches from every tower export. Masonry courses remain.
5. **Tower tonal depth:** corrected the warm gradient to explicit user-space coordinates across the face, strengthened its dark-to-light range and darkened the cool limestone shadow. Added fading contact shadows beneath tier junctions and a restrained 0.5 px softened stroke along the outer shadow edges.
6. **Harbour composition:** the 100 px title header and 800 px scene now fit together in the first 1440 ? 900 viewport. Raised the tower and shortened the panel; arranged ENT/Pediatrics, Ophthalmology and Neuropsychiatry across three waterlines in the reference order. Hull wakes meet those lines. Labels use plain text with a subtle text shadow, with no solid chips. The complete native inventory and 4? inspection remain below the composition.

Updated build-assets.py and regenerated the existing SVGs and preview.html in place. The supplied composition/full renders and both reference images informed these changes. XML checks parsed all 13 exports, found no prohibited SVG elements or unresolved internal paint references, and compared five distinct level files with the default equal to level 4. These are structural checks, not a visual-quality verdict.

A fresh local Chrome screenshot attempt failed with GPU initialization errors and produced no screenshot. Round 2 display-size readability, tonal balance and composition still await human rendering/review. The render/chrome-round2 profile is left in place; no files were deleted and no processes were stopped.


## Round 3

1. **ENT ear:** replaced the enclosed spiral/question-mark construction with an open-left outer helix, a short rounded lobe and a separate inner antihelix curl. Retained the shared 2.2 px rounded ink stroke. The eye, brain and growth-curve paths are unchanged.
2. **Ship lighting:** extended the sail gradient across the whole hanging face, with a stronger cool blue-grey lower left and pale warm gold upper right. Hull shading now runs diagonally from cool dark wood to a warm right bow. The gunwale grades from cool left to gold right; sail rim is 1.75 px, mast/yard and bow rims 1.5 px, gunwale 2 px. The mini ship has a cool sail and a separate warm right gunwale highlight. Sizes remain 84 x 66 and 22 x 17.
3. **Tower tone:** each lit tier now has its own full-width gradient with deep warm left shadow, a brighter highlight right of centre and a restrained edge midtone. Split the former combined contact-shadow path into three independent gradients so each cornice casts its own short fading shadow. Darkened those contact shadows and added a softened 2 px shadow-side edge blend. Mastery cutoffs (253/176/99/56), light overlay opacity, upper dimming and lantern/halo progression remain unchanged; the default still equals level 4. No isolated stone patches were added.
4. **Composition:** moved ships to panel x positions 215, 410, 555 and 690, spanning the water around the tower. Existing water-band y positions and native ship sizes remain; wakes stay on their bands and labels fit inside the panel.

Updated build-assets.py and regenerated the SVGs and preview.html. Reviewed the supplied round-2 renders and the original references. Local Chrome successfully rendered render/composition-r3.png and render/inspection-r3.png; inspected the composition at display size, the five tower levels together and the four ship emblems enlarged. These are visual review aids awaiting human judgment. Structural checks parsed all 13 SVGs, found no prohibited elements or unresolved paint references, and found five distinct mastery exports with pharos.svg equal to level 4. No files were deleted and no processes were stopped.


## Round 4

- ENT only: replaced the stroked spiral with one solid dark-ink outer-ear silhouette, broad at the top with a rounded lower lobe and a left-facing tragus notch. Even-odd cutouts expose the actual linen gradient through the branching antihelix and concha/canal. Ship geometry, lighting and all other emblems remain unchanged.
- Lighthouse levels 1-4: enlarged the warm lantern halo with an E9B866 centre, CDA853 falloff and transparent perimeter. Halo width and intensity increase with level; level 4 spans 118 px, beyond the 102 px stone podium and much wider than the lantern. Added a near-white warm flame core, soft gold bloom along lit courses and fire-facing edges, glowing openings only on lit tiers, and a warm pool at the quay. Existing mastery height cutoffs remain unchanged. Level 0 retains its original export; pharos.svg matches level 4.
- Dimensions remain 120 x 340 for towers and 84 x 66 for ships. No viewBox expansion or preview layout change was needed. The build source was updated to preserve these changes on regeneration. The other six SVG assets and preview.html retain their previous bytes.
- Rendered and inspected render/composition-r4.png at native display size and render/inspection-r4.png with the five levels together and enlarged emblems. Compared the ear against ?, @, e, 6, 9 and C: the filled lobe, left notch and branching negative spaces read to me as an ear rather than those symbols. This is a visual judgment awaiting the owner's check.
- Structural checks parsed all 13 SVGs, found no prohibited elements or unresolved internal paint references, and found five distinct mastery files with the default equal to level 4. No files were deleted or processes stopped. The local render profile and one-time update script remain in this folder.
