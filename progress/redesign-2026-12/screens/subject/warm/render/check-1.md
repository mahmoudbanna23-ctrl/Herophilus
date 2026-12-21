# check-1: warm subject page
Verdict: FAIL (check_warm.py re-run passes, but it does no rendering; renders refute two items)

Fixes, ranked:
1. Meander never appears: warm.css:35 uses CSS `mask:url(svg/meander.svg)`; Chrome blocks mask images over file://. Zero Greek lines in any render. Use background-image/inline SVG, re-render.
2. Meander path (svg/meander.svg) is an irregular stroke, not a verified repeating key; redraw as a true repeating key and eyeball the joins once visible.
3. Lamps read as gravy boats: wide bowl plus arrowhead-like spout on "New"; flame is a leaf. Make the spout a narrow pinched nozzle, a taller bowl, a teardrop flame on a wick.
4. Started and finished lamps differ only by flame size and fill at 36 px; finished halo is near invisible. Strengthen the halo rings and the fill difference.
5. Header band ends in a hard edge at the hairline (laptop y~88): picture starts abruptly under the header. Soften it or run the strip behind the header.
6. Large empty gap between "Paper 1" heading and first hairline (where the meander should sit); close once the meander shows.
7. Endpoint (olive-brown) and Grade Gain (brown) tags are close in hue; push Grade Gain toward terracotta/rose.
Passed: strip (ship, Pharos, lamps visible at all 3 sizes; portrait crop good), warm brown not muddy, gold primary buttons stand out, medallion clean, single-chapter groups keep number and gaps, features preserved, no emoji/people/neon/purple.
