PASS WITH FIXES

1. doc-ipad-port, section 02 table (part3): "The give-away" column, the most tested one, is cut mid-word with no sign the box scrolls. Fix: visible scroll cue, or fit/stack it.
2. book-laptop p.4: the "side by side" table becomes one tall record list (two diseases a page), so comparison is lost; page opens on a bare rule with no sign it is a continuing table. Owner should see and accept this.
3. book-ipad-land p.3: section 02 starts at the foot with only its intro, about 180px blank below; "must know" tag drops under the heading (unlike doc pages).
4. book-laptop, book-ipad-land: back/test/PDF buttons sit about 8px under the gold-diamond hairline; cramped next to the 32px on the other pages.
5. home-laptop, list-laptop: "specimen" / "specimen counts" chips on nearly every card and row are clutter; hide before showing the owner.
6. doc-ipad-port: header hairline is gold; laptop pages and the approved question page have it grey.
7. doc pages and home: full lines run about 75-85 characters (intro, home blurb), over the 60-72 brief; the reported 59 is an average including short last lines.
8. No light-theme book render in the set. I made one in my scratchpad: sheet is pale, not white, and reads as a sheet. Add it to render.py.
9. All theory pages highlight "Subjects" in the top bar; confirm Theory is meant to live there.

Checked: check_theory.py failures 0; lecture text matches the JSON in doc-laptop, doc-light and both books (only the id "infection-rash" absent, correct); no wrapped labels, emoji, glass or white sheet.

Show the owner:
- doc-laptop-view.png
- doc-laptop-part3.png
- book-laptop-view.png
- doc-light-view.png
