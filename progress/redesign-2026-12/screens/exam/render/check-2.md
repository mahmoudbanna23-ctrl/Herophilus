PASS WITH FIXES

Checks: check_exam.py clean (14 pages, 0 failures). `**` count 0 in all 14 pages (grep -c said 2 per file; wrong, recounted with python).

1 confirmed - ENT stems render bold, no raw marks.
2 confirmed - backdrop 3 / 2 unanswered matches dialogs; tab is Mock exams.
3 confirmed - single spaces.
4 confirmed - Weak / Shaky under each score (only those two bands in sample).
5 half, as claimed - icons on chips and headers; no module colour (no hue token found in system or warm tokens).
6 confirmed - due now: gold, bold, 2px border, hourglass; "in 3d" muted.
7 confirmed - hourglass on length cards; module cards tight (Ophthalmology, off, still mostly blank).
8 REFUTED - approved subject chapter cards use bright --line-control (warm.css `button,.quiet,.chapter`; r4-laptop-part3.png). Builder set `.warm .list-row` to dim --line-subtle, so rows no longer match. Round-1 item 10 rested on a wrong premise.
9 confirmed - NOTES says drill 24 replaces 19.

New / left over
1. Review and weak rows now dimmer than approved subject cards (fix 8). Use --line-control, or owner accepts dim.
2. ENT and Neuropsychiatry icons read as small solid blobs at chip size; ear and brain hard to tell.
3. Left from round 1, not in FIX-1: "?..." on stems that were not cut (review).
No new clipping, wrapped labels or overlap in the renders looked at (topics sheet bottom row scroll-cut as before).
