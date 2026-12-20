# check-1: subject page (refuter)
Verdict: PASS WITH FIXES.
Measured: all var() defined, no colour literals in html/css, radius only tokens (2/6/12), no emoji/gradient/shadow. Self text contrast dark 9.56 / 4.76, light 14.34 / 6.17 (re-computed, match). Touch: 48px css rule (not rendered-measured).
Fixes (ranked):
1. laptop/ipad-*.html + build_subject.py: NOTES claims "Open saved mock exam" beside Dashboard (render.js:77-82); it is absent from all three HTML files. Add it or correct NOTES.
2. --fill-self (#263A3A) vs --fill-endpoint (#3B3A31) luminance ratio 1.05; separation is hue only, subtle. Push self further toward blue-green (more chroma) or add a text-distinct cue.
3. 60 identical "Theory · Locked" rows plus identical 29%/72% sample numbers = noise, not scannable. Show locked state once in the header/section; per-row only when different. Vary sample data.
4. Group heading repeats the single chapter name ("Normal Development" / "Normal Development · Continue"). Compress single-chapter groups to one row.
5. Chapter list is ~9 laptop screens with no jump/collapse per group; consider paper anchors.
Other: first screen useful on all three (subject, progress, actions, sources visible; chapter list begins below fold on laptop, fine). Portrait genuinely reflowed. Not checked rendered: touch-target pixel sizes, Mental Health row visually, later parts.
