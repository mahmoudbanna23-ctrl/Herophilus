PASS WITH FIXES

check_shell.py: PASS, 20 pages, 42 source states, errors [] (it says rendered:false; it misses all below).
Entrance pages do belong with the approved home (same harbour, panel, gold). No emoji, purple, neon, blur, wrapped labels or invented clinical facts. file:// swap is explained in NOTES.

Problems, most serious first:
1. jump-laptop: legend (Current / Correct / Wrong / Not answered / Flagged) has no colour keys. Root cause for 1-4: build_shell.py:44 drops every inline style; the empty .sw/dot spans get no CSS.
2. schedule (laptop, ipad, light): legend Today / Missed / Done / Free has no keys; done and missed marks look identical apart from which button is boxed.
3. profile-edit: Delete is the same as Cancel; source draws it in the danger colour.
4. flagged: per-row gold dot gone, leaving an unexplained left indent.
5. profile-edit: 5 of 8 portrait tiles are blank boxes (only 3 images supplied). Fill before showing the owner.
6. gate-signin-ipad-port: crop loses the lighthouse, leaving dark water and a ship edge; set background-position for portrait.
7. empty-term: eyebrow reads "Year 1 · 1 semester"; should be "1st semester" (specimen TERMS name).
8. case (laptop, ipad): controls stacked under the answer box, not in the approved question page's right-hand action card (laptop); two back arrows.
9. session-laptop: "No sessions yet" card is about 850px wide under a 1280px setup card.
10. profile-edit: "PIN (optional)" touches "Upload a photo"; avatar preview floats detached at right; plain frame tile smaller than the other three.
11. moved-laptop: old-style figures make 1 / 0 / 4 sit unevenly; use lining numerals.
12. toast: whole page dimmed (the brief asked for it); the real toast does not dim, so tell the owner.

Best 5 to show the owner:
- gate-signin-laptop-view.png
- gate-profiles-laptop-view.png
- term-picker-laptop-view.png
- report-laptop-view.png
- schedule-ipad-port-view.png (after fix 2)
