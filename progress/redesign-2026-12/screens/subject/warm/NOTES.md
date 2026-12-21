# Subject warm study — round 3

Static design data awaiting human review. Source checks only; no rendering or visual-fit claim. All writes are in this warm folder. The old variant, system tokens, live app and Semester 8 remain untouched.

## Build and check

From this folder: `python build_warm.py`, then `python check_warm.py` (Python with Pillow). The builder reads the parent builder as source and executes only its data/markup section, before its file-writing loop. It does not import it or create a parent bytecode cache. All buttons remain static, as in round 2.

The check compares all button text and chapter IDs in order with the old HTML, and chapter totals with the old source-checks.json. That report contains totals, not ID arrays. The unchanged sample totals are 60 chapters, 22 groups, 2,879 questions and 1,206 answered (42%). All old labels, counts, accuracy values, saved mock, bank selection, Continue/Restart labels and theory status remain. The only new text is the requested lamp legend and restored single-group headings. Four completed chapters have finished lamps; the empty row has none.

## Composition decisions

- Laptop: 1440px canvas, 440px painted band. Landscape: 1180 × 820 target, 420px band. Both retain ship, Pharos and quay lights, with progress moved into the left title panel. Full document scrolling remains intentional.
- Portrait: 820 × 1180 target, 690px band, object-position 66% center. The header and back buttons sit above the ship; the title and progress panel start below its bounding box. This deliberately spends more vertical space on the painting. The rightmost quay lamps are outside this portrait crop; the ship and Pharos remain inside it. No text is placed over the ship.
- Dark brown surfaces, cream text, brighter old-gold counts and progress, warm borders, and distinct olive/blue/rust/teal bank fills. Grade Gain moves from purple to clay. Light theme is papyrus, selected through the existing root data-theme attribute; no theme-switch feature is added. Header/title keep cream ink on a dark scrim in both themes.
- The header gold hairline has one centered diamond. The 88px medallion reuses the source ship's growth-curve motif. Every group, including single-chapter groups, has its index, heading and identical margin/padding rules.
- The Greek line is an open, single-weight squared meander with matching horizontal tile endpoints. One appears below each paper heading, including Model Final Exams; groups use plain hairlines. There is no pattern behind chapter text.
- Lamps use a shallow bowl, short spout and ring handle at 36px. New is outline only; started has a small flame and half fill; finished has a larger flame, full fill and two flat translucent halo layers. State is also available in image alternative text and existing answered counts/percentages; the legend names all three states. No motion, blur, people or emoji.
- Radii stay at 2/6/12px; the medallion and lamp halo use circles. Gold-filled buttons remain exclusive to primary actions. Gold progress bars and requested lamp fills communicate state.

## Evidence and limits

The generated CONTRAST.md lists the complete measured text/control table for both themes; source-checks.json includes numeric PNG/scrim measurements and crop coordinates. The checker enumerates actual PNG colors and finds the brightest resulting pixel after the actual scrim alpha, using sRGB luminance. It checks the whole painting rather than a sampled patch, and includes the light/dark fade endpoint as a conservative bound. Text on the painting is contained by the scrim panel, header scrim or opaque buttons.

Calculated ratios from this run:

| Pair / minimum across checked surfaces | Dark | Light |
|---|---:|---:|
| All audited text pairs, minimum | 6.327:1 | 4.883:1 |
| Control/focus pairs, minimum | 4.272:1 | 3.639:1 |
| Muted on Endpoint | 7.032:1 | 6.757:1 |
| Muted on House | 6.821:1 | 7.156:1 |
| Muted on Grade Gain | 7.052:1 | 6.203:1 |
| Muted on Self assessment | 6.653:1 | 6.425:1 |

The artwork is 2172 × 724. Its brightest pixel after scrim compositing originates at RGB (255, 253, 208); the scrim alpha is 235/255. Conservative painted-text ratios, also accounting for the papyrus fade, are 12.305:1 primary, 8.652:1 muted and 8.229:1 gold. Computed ship bounds are x 805.52–991.16 / y 122.54–291.60 on laptop, x 664.83–827.27 / y 124.72–272.65 on landscape, and x 332.94–599.79 / y 204.90–447.93 on portrait. These are image-transform calculations, not rendered observations.

Text minimum is 4.5:1; muted text on dark bank tags must exceed 5:1. Control outlines and focus indicators are checked at 3:1, including hover/pressed surfaces. Primary controls use gold-fill contrast in dark and dark-outline contrast in light. Decorative low-contrast section lines and halo rings are not controls. Disabled text is included in the text audit even though it is ordinarily exempt. iPad buttons declare at least 44px width and 48px height; those are source declarations, not measured hit boxes.

Human review remains necessary for lamp recognition at 36px, meander appearance, actual font wrapping, backdrop/title balance and device fit. The attached artwork and existing screenshots informed placement; no new screen was rendered.

Future build-time motion locations only: flame appearance when a chapter finishes, progress bar changes, and the header diamond on navigation. This study implements none of them; any future motion must honor reduced-motion settings.

## Round 2

This section supersedes the earlier panel, mask, lamp and Grade Gain descriptions. Changes and calculations are data awaiting human review.

- Replaced the file-blocked CSS mask with a repeating SVG background image. The 32 x 16 px key uses a fixed 2 px grid, one 1 px gold stroke at 65% opacity, and a continuous rectangular inward/outward turn. Numeric path checks require entry (0,14), exit (32,14), horizontal join tangents, grid alignment and no self-intersections. Reduced Paper-heading bottom spacing from 32 to 24 px and its bottom margin to 12 px.
- Redrew all lamps on a 36 x 36 grid with a rounded clay reservoir, narrow right nozzle, round wick hole, left ring handle and top filling hole. New has an unfilled body and no flame; Started has a gold lower half and small teardrop; Finished has a fully gold body, tall teardrop and two outlined halo rings at 55%/80% opacity. The existing legend, text alternatives and progress labels remain.
- Removed header, navigation and title-block scrim rectangles. The painting remains full bleed from y=0, with one shared horizontal scrim behind desktop text and a continuous bottom fade. Portrait retains its existing crop and ship clearance, using a top scrim that fades before the sail and a bottom fade completed before title text; no title rectangle. Light-theme scrim and hero ink now use papyrus/dark ink to retain contrast after the fade into the light page.
- Grade Gain now uses muted rose/plum (#462B3B dark, #E9CBD6 light), following the explicit fix request; Endpoint remains olive-ochre. Calculated muted Grade Gain contrast: 7.296:1 dark, 6.174:1 light. All dark-bank muted text exceeds 5:1.
- Ran `python build_warm.py` and `python check_warm.py`: all three pages passed source assertions for unchanged button labels, ordered chapter IDs, 60 chapters, 22 groups, 2,879 questions and 1,206 answered, defined tokens, colour placement, contrast, crop geometry and declared iPad minimum targets. The checker now tests SVG join coordinates and lamp structure, and audits both themes against PNG colour extrema composited under the shared scrim, plus the solid fade endpoint.
- Painted-text calculated minima: dark 8.229:1; light 5.011:1. General text-pair minima remain dark 6.327:1 and light 4.883:1. Full results are in CONTRAST.md and source-checks.json. These are conservative source calculations for the intended text regions, not rendered pixel or hit-box measurements.

No new rendering was performed, as BRIEF.md requires source checks only. Existing supplied screenshots informed the fix. Human review remains necessary for the visible file:// meander, lamp recognition at 36 px, smooth backdrop composition and actual font/layout bounds on all three sizes. All writes stayed within this warm folder.
