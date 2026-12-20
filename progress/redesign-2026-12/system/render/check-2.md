# Check 2 (fix round 1) - PASS WITH FIXES (minor)

1. Bank tags: separated. Measured text/fill (primary/muted): dark E 9.11/4.54, H 9.54/4.75, G 9.60/4.78, S 9.45/4.71; light E 15.04/6.47, H 14.42/6.20, G 11.93/5.13, S 14.36/6.18. All >=4.5. Visible in r2-part4 (dark) and r2-part9 (light).
2. iPad label: fixed (source + render).
3. Locked row: gold-muted bar + "Locked" text, distinct from greyed empty row. Bar 4.66:1 light, 4.58:1 dark.
4. Light gauge gold #CDA853 vs track #585A5D: 3.07:1 (>=3). Dark 4.03:1. Visible in r2-part7.
5. Page ends on light background (r2-part9). 
Regressions: none seen; every var() defined (0 missing).
Remaining:
- Minor: dark Endpoint (#3B3A31) and Self (#2F3A30) are both low-chroma olive; hue-distinct only faintly. Raise Self chroma or shift to teal.
- Minor: light gold fill vs card surface 2.12:1 (only the track gives edge); fine while track is always present.
