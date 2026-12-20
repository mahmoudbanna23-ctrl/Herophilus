# Fix round 1 — design system board

Read `BRIEF.md`, `NOTES.md` and `render/check-1.md` (independent review: PASS WITH FIXES).
Same rules as BRIEF.md: write only in this folder, no render, no git, no network, no deletes.

1. `tokens.css`: the Grade Gain and Self assessment tag fills are nearly identical (#333438 vs
   #32373B dark; same in light). Give them clearly different hues that still sit in the palette
   (Grade Gain = muted pink, Self assessment = pick a muted hue not used by the other three banks),
   in both themes. Re-measure tag text contrast and update NOTES.md.
2. `index.html`: label "Ipad" must read "iPad".
3. Locked and empty chapter rows look identical. Keep empty = greyed (no questions yet); give
   locked a small flat padlock-free marker that is not a letter — e.g. a short gold-muted bar
   or a dot — plus the word "Locked" in muted text.
4. Light theme: gold progress fill on the light track is 1.97:1. Darken `--fill-track` (light)
   or add a 1 px `--line-*` outline to the track so the fill reads at ≥3:1 against its neighbour.
   Record the measured value.
5. Remove the stray dark strip below the light section (page should end on the light background).

Re-run your checks (contrast script, var() defined, UTF-8). Append `## Round 2` to NOTES.md.
