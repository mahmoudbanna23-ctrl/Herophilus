# Theory reader — FIX-1 (round 2)

Same grant, rules and render command as `BRIEF.md` (write only inside `screens/theory/`; never
`app/`, never `screens/exam/` or `screens/shell/`). Fixes from `render/check-1.md`, in order:

1. iPad portrait wide table: the "The give-away" column is cut mid-word with no cue. Make the
   most-tested column always visible: either stack each row as a card on narrow widths (column
   names as labels), or keep the first + give-away columns fixed and scroll the rest with a clear
   visible cue. Pick the one that reads best; say why in NOTES.
2. Book reader, laptop p.4: a comparison table must stay a table across pages. If it breaks across
   a page, repeat its header row on the next page and mark "table continues".
3. Book iPad landscape p.3: no section heading may start in the last ~20% of a page (move it to the
   next page); the "must know" tag stays on the heading's line.
4. Book pages: give the top buttons room under the hairline (at least 16 px), nothing cramped.
5. Remove the "specimen" chips from the pages; record specimen numbers in NOTES.md only.
6. iPad portrait header hairline: grey like the other pages (gold only on the small diamond, as on
   the approved question page).
7. Intro and the home blurb: cap the measure to 60-72 characters a line.
8. Add `book-light-laptop.html` (light theme) and render it.
9. Top bar: the active tab on theory pages is the Theory/notes item, not "Subjects" — whichever
   item the approved home names for notes; if none exists, leave none highlighted and say so.

Re-run `check_theory.py` (extend it: table header repeated on a split, no heading in the last 20%
of a page), re-render every page as `render/r2-<page>`, look at each. Wrap up by ~50 tool calls.
