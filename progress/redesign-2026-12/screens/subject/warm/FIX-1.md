# Warm page fix round 1

Read `BRIEF.md` (same rules and write grant: only this folder) and `render/check-1.md` (independent
review: FAIL). Look at `render/laptop-view.png` and `render/laptop-part2.png`. Fix, rebuild the
three pages through `build_warm.py`, re-run `check_warm.py`, append `## Round 2` to NOTES.md.

1. Meander lines never show: CSS `mask:url()` is blocked over `file://`. Use `background-image`
   (or inline SVG). Redraw `svg/meander.svg` as a true Greek key: one square-spiral unit on a fixed
   grid that tiles seamlessly left to right (check the join numerically in check_warm.py: the path
   enters and exits at the same y). Thin, single weight, low-contrast gold.
2. Lamps read as gravy boats. Redraw all three on one 36 px grid: shallow round clay body seen from
   the side, a long NARROW nozzle to one side ending in a small round wick hole, a small ring handle
   on the other side, a little filling hole on top. Flame = a clear teardrop standing on the nozzle
   tip (never a leaf or arrow). New: outline only, no flame. Started: body half gold, small flame.
   Finished: whole body gold, tall flame, a visible flat halo (two clear rings behind the flame).
   The three must differ at a glance at 36 px.
3. Header: on laptop the painting starts with a hard edge at the header hairline, and the header
   and title block sit on dark boxes whose edges show against the picture. Let the painting run
   full bleed behind the header too, under one soft left-to-right warm scrim (dark left, clear
   right) and a soft fade at the bottom; no box edges. Text contrast still >= 4.5:1 (re-measure).
4. Endpoint and Grade Gain tags are too close in hue. Move Grade Gain toward a rose/plum, keep
   Endpoint olive-ochre; text >= 4.5:1 (dark muted >= 5:1).
