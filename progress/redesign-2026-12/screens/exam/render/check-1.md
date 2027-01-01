PASS WITH FIXES

1. review-* (all 3), ENT rows: raw markdown shows on screen ("**tensor tympani**", "**NOT affected by ...**"). The live code escapes the same way, but the mock-up must not show it: render bold or strip it.
2. mock-handin-laptop, mock-score-*: dialog says 3 unanswered / 2 blank, paper behind still says "13 unanswered" (and "Subjects" is the active tab, not "Mock exams"). Fix in the builder's backdrop substitution.
3. mock-setup-* and topics backdrop: double gaps in "20 of  35  chapters · 1 of  2  sources" (number spans spaced by the button's flex gap).
4. weak-*: score bands (38 to 71 %) are told apart by nothing but the number; brief asks icon or word (live code uses colour).
5. review-*, mock-setup-*: module icons (live ico(m.icon) on chips and group headers) are gone; only a tick or dash remains. Module colour also gone (NOTES: no hue tokens).
6. review-*: "due now" and "in 3d" tags look identical; only the small text differs. Passes the letter, weak at a glance.
7. review-*: "?…" on stems that were not cut (e.g. "...in the UK?…"). Faithful to live code; add the ellipsis only when cut.
8. NOTES.md "Owner review needed" still says drill total 19 is retained; pages show 24 (build_exam.py:110 says it was changed). 24 is consistent; update the note and tell the owner the brief's 19 was replaced.
9. mock-setup-*: length cards dropped the small hourglass/clepsydra icon of the live card (an icon, not her figure); module cards are mostly empty boxes, Ophthalmology most of all.
10. review-*, weak-*: row borders are much brighter than the approved warm cards, so the lists look busier.

Checks: check_exam.py ran clean (14 pages, 209 source fields, 297 buttons, 96 contrast pairs, 0 failures). Palettes right per page; no clipped or wrapped button labels, no emoji/figures/purple/glass; dialogs centred with scrim; iPad portrait restacks well. 3 chapter names and all 13 stems match ref/sample-data.json (rows: full or 96-char cut). Topics sheet scrolls inside the dialog (bottom row cut mid-chip, expected).

Show the owner:
- results-laptop-view.png
- mock-score-ipad-port-view.png
- mock-topics-laptop-view.png
- review-laptop-view.png
- weak-ipad-port-view.png
