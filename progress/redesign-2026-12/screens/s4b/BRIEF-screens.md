# S4b — redraw the remaining screens on the kit (shared builder brief)

ROUTE-OK: Figma Starter cap spent, Codex ~45 min per job, owner wants speed; three bounded HTML builds run in parallel.

## Context
The owner rejected the r2 screens in `screens/exam`, `screens/theory` and `screens/shell`. He ticked four faults: plain and empty, the screens don't match, cluttered layout, and colours and type.

He approved one pilot look, now rebuilt as `screens/s4b/results-laptop.html` on `screens/s4b/kit.css`; the render is `screens/s4b/render/results-r1-view.png`. LOOK at that render first. Every screen you build must read as the same app: the same top bar, gold rule with diamond, page title with hairline, the panels and the type.

## Rules
- Read `screens/s4b/kit.css`, `screens/s4b/results-laptop.html` and `screens/s4b/NOTES.md`.
- Link `kit.css`; do not fork it.
  - A screen that needs something new puts it in its own file: `screens/s4b/<group>.css`, where `<group>` is exam, theory or shell.
  - That file may use only the kit's variables. No loose hex.
- **Content.** Take every word, number, chapter name and id from the matching r2 page, named `screens/<group>/<name>-laptop.html`. Never invent clinical text or chapter names.
- **Layout.** Redesign it to the pilot's discipline.
  - One clear focal point per screen.
  - At most one primary (blue) button.
  - Group content in a panel, with hairline separators instead of boxes inside boxes.
  - Generous space.
  - No badges-everywhere, no emoji, no chirpy copy.
- **Palette.** Keep the r2 page's palette family. Answer and exam screens use marble (the default). Browse lists use the kit's `.warm` body class: subjects, lists, schedule, flagged, weakest chapters, theory list.
- **Top bar.** Each screen sets its own active nav tab, or none.
- **Size.** Laptop 1440×900 only. A screen may scroll if its content needs it, but the top part must compose well at 900.
- **Clepsydra.** The Clepsydra is the owner's own artwork. Never draw her and never draw anything that looks like her. Where r2 showed her, leave an empty, softly outlined slot labelled in small muted text "Clepsydra artwork".
- **Avatars.** Plain circles with the profile's initial.
- **Icons.** Reuse the icons r2 used, if they exist as files under `progress/redesign-2026-12/icons-c-flat/`. Otherwise use no icon.
- **Write scope.** Only the files named below, inside `screens/s4b/`. Never open `app/` or `Semester 8/`.
- **Check.** A script checks every page parses, every class is defined, and there is no loose hex outside the kit's token blocks.
- **Limits.** Do not render and do not commit. Stop by 50 tool calls. Write each page to disk as soon as it is done.
- **Report.** At most 12 lines: the pages written, the check result, any r2 content you had to drop and why.
