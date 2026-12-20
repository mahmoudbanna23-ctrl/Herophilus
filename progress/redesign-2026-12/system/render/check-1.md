# check-1 — S3 design board — PASS WITH FIXES
Date 2026-12-20. Refuter read all 9 parts + home-r4; page not cut off (ends with 10 Study surfaces, light, then a stray dark strip).

1 Sections: all 10 present in dark AND light (colour, type, spacing/radius, buttons, cards, progress, question, forms, overlays, mini-frames).
2 Look: matches home (gold, serif, flat, opaque). No emoji, blur, gradient, neon. Radii via tokens only 2/6/12; shadow none. Copy calm.
3 Contrast re-run (WCAG script): on-gold 8.00, muted/surface 6.36, focus/bg 7.92, correct 5.51, wrong 4.69, light muted 7.31/6.76, light correct 6.77, wrong 6.66, light focus 7.08. All match NOTES.md. Not covered by NOTES: gold #CDA853 on light bg = 1.97 (gold gauge/tally fill vs light track ~1.3) — decorative, % text beside it, but weak.
4 Tokens: 0 undefined var(); light block is declarations only (plus .theme twin selector); families separate.
5 States: six option states distinct in both themes; correct/wrong carry check/cross + words. Defect: bank tags Grade Gain (#333438) and Self assessment (#32373B) near identical in dark; light Grade/Self also near identical — only label tells them apart.
6 Visual: no overlaps/clipping. Mini-frames tiny text (expected), mostly empty.

Fixes, ranked
1 tokens.css --fill-grade / --fill-self (both themes): separate hue/lightness so tags differ (e.g. tint grade toward terracotta, self toward neutral). Re-measure.
2 index.html mini-frame label "Ipad" -> "iPad".
3 Chapter rows: locked vs empty look identical; add lock glyph/text marker or different treatment.
4 Light-theme gauge/tally: darken --fill-track or add outline so gold reads >=3:1 (or note exemption in NOTES).
5 Stray dark strip under light section: body bg / wrapper height.
