# Fix round 1 — subject page

Read `BRIEF.md`, `NOTES.md`, `render/check-1.md` (independent review: PASS WITH FIXES). Same rules
as BRIEF.md (write only here + `../../system/tokens.css`/`NOTES.md`; never open `app/data/`; no
render, git, network or deletes). Rebuild the three HTML files through `build_subject.py`.

1. "Open saved mock exam" (render.js 77-82, beside Dashboard) is missing from all three pages.
   Place it where the live app shows it (it only appears when a saved mock exists — show that
   state, and say so in NOTES.md).
2. `tokens.css`: `--fill-self` vs `--fill-endpoint` luminance ratio is 1.05 in dark — they differ
   only slightly in hue. Give Self assessment clearly more blue-green chroma (both themes) so it is
   distinguishable from the Endpoint olive at a glance; keep text >= 4.5:1; record values.
3. Chapter list: "Theory · Locked" repeats on all 60 rows and sample progress repeats (29%, 72%).
   State theory availability once at the section/group level when it is the same for all rows,
   and vary the sample numbers realistically (some 0, some partial, a few complete).
4. Single-chapter groups repeat the name as heading and row. Collapse to one row (no separate
   heading) when a group has exactly one chapter.

Re-run your source checks. Append `## Round 2` to NOTES.md.
