# Check r3 - verdict FAIL (ear improved, brain and beam not fixed)

1. Ear (ship-ent.svg): zoom shows a fat dark bean with a C groove and a right-side bump; reads as an ear at 4x, though close to a "C" on a blob. At 1x (about 12 px wide) it looks like a dark "C"/"6" blob. Better than r2 (f/?) but not clearly an ear at 1x.
2. Brain (ship-neuropsychiatry.svg): FAIL. Still a small cloud, about 75 x 60 at 4x, barely wider than tall. Fold lines read as "S" and "2" letter shapes. No clear 4-5 lobes, no visible cerebellum or stem. Far smaller than the sail allows.
3. Beam (beam.svg): FAIL, essentially unchanged from r2. Old C: top edge about 5-6 deg below horizontal, bottom edge about 16 deg, bright wedge. r3 (estimate from image): top about 13 deg, bottom about 29 deg, ends near y=400-540 at left edge. Still too steep; brightness near the lantern is similar.
4. 30%: PASS. Lining numerals, size matches old C. Wave hairlines are visibly softer.
5. Regressions: none new. Flat style, palette, no faces. Brain folds look letter-like, which breaks the no-letters rule. Sails not enlarged, so the signs stay small.

Fixes, ranked:
1. beam.svg: lantern at about (520,300) in the 1x page. At left edge x=64 use top y about 340 and bottom y about 432 (top about 5 deg, bottom about 16 deg below horizontal). Keep full brightness at the lantern.
2. ship-neuropsychiatry.svg: use a sail-filling brain at least 1.4:1 wide. 5 round bumps on top, flat base, a cerebellum circle at lower back, short stem. One C-curve fold only; no S/2 shapes.
3. ship-ent.svg: enlarge the ear to the full sail height and widen the groove, so it survives 1x.
