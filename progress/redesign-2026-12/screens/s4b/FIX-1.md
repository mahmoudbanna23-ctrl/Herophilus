# S4b FIX-1 (shared brief, three builders)

ROUTE-OK: this is a fix round on pages the Claude builders made; Figma's cap is spent and the owner wants speed.

## What to read first
1. The independent check: `screens/s4b/render/check-1.md`. It gives one line per screen plus the top-5 fixes.
2. Your screen's render, `screens/s4b/render/<name>-r1-view.png`.
3. The standard, `render/results-r1-view.png`.

Keep `BRIEF-screens.md`'s rules.

## Fixes that apply to everyone
- Fix every FAIL line in `check-1.md` that belongs to your pages.
- Nothing may say "specimen text". Replace it with real text from the r2 page or from `screens/exam/ref/sample-data.json`. If no real text exists, drop that element.
- Empty lower halves. Where a page's content ends above ~550 px of the 900 px view, fix the composition without inventing content: widen columns, enlarge the focal element, or centre the block vertically. Do not pad it with filler.
- Do not widen the fix beyond your files.

## File ownership
- **Builder EXAM** owns `kit.css`, `exam.css` and the 6 exam pages, plus these kit fixes:
  - **(a) Warm primary button.** It renders pale with dark text. It must be the same Egyptian blue as marble (`--primary` from `tokens-marble.css`) with white text in `.warm` too. The check is contrast at least 4.5:1 against the darker stop.
  - **(b) Active nav underline.** The underline collides with the gold diamond on the Review tab. Move the underline up so it sits just under the text, clear of the rule.
  - **(c) mock-setup.** Length options wrap, and there is no visible Start button. Add the primary "Start" from the r2 page. It must be visible in the first 900 px.
- **Builder THEORY** owns `theory.css` and the 4 theory pages. Fix the doc indents and the over-wide table; the table may scroll horizontally inside its sheet if it must. Fix the book composition.
- **Builder SHELL** owns `shell-a.css`, `shell-b.css` and the pages `toast`, `gate-signin`, `profile-edit`, `case`, `flagged`, `schedule` and `session`.
  - **toast**: stop iframing `../question/...`. Draw the backdrop with the kit's top bar, the way `jump-laptop.html` does, and put the toast on it.

## Finishing
- Re-run your group's check script.
- Do not render and do not commit.
- Stop by 40 tool calls.
- Report in 8 lines or fewer.
