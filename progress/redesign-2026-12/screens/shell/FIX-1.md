# Shell screens — FIX-1 (round 2)

Same grant and rules as `BRIEF.md` (write only inside `screens/shell/`; never `app/`, `../exam/`,
`../theory/`; no git). You still cannot render; source checks only. Fixes from `render/check-1.md`:

1. `build_shell.py` (~line 44) drops every inline style from the source markup, which removed the
   colour keys and dots below. Turn each into a class with a token colour instead of dropping it.
   - Jump sheet legend: colour keys back.
   - Schedule (all 3 pages): legend keys back; done vs missed marks told apart by icon AND
     colour, never colour alone.
   - Flagged: row dots back (no blank indent).
2. Profile edit: Delete is a danger action — give it the danger treatment, clearly unlike Cancel.
3. Profile edit: all 8 portraits now in `ref/av/` (5 were missing); show every one.
4. Profile edit: PIN label must not touch Upload; anchor the preview; even frame tiles.
5. Sign-in iPad portrait: the lighthouse is cropped out — reposition the background so it shows.
6. Empty term: "1 semester" should read as the source writes ordinals ("1st semester") — check
   `ref/theory.js` `termName`/`termChips` for the real wording.
7. Case page: use the approved question page's layout (right-hand action card on laptop, as in
   `../question/laptop-unanswered.html`); only one back control.
8. Session: "No sessions yet" card same width as the card above.
9. Moved: lining numerals (`font-variant-numeric: lining-nums tabular-nums`).
10. Toast: the real toast does NOT dim the page — remove the scrim from `toast-laptop.html` (the
    first brief was wrong to ask for it).

Update `check_shell.py`: no inline style dropped without a class replacing it; every portrait in
`ref/av/` referenced on the profile-edit page; toast page has no scrim. It must pass. Add a Round 2
section to NOTES.md with each fix and where.
