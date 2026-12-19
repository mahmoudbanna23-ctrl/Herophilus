# Fix round 1 — flat C polish

Read `BRIEF.md` and `NOTES.md`. We rendered your `index.html`: `render/home-r1.png` (attached,
1440 x 900) next to `ref/old-C.png` (attached). Independent review: **PASS WITH FIXES** — style,
layout, texts, numbers, crisper lighthouse and ships, smooth lantern glow all good. Fix, in order:

1. **Encoding bug** (`index.html`): the "·" separators in the Continue card ("ENT · Otalgia ·
   question 20 of 46") render as "?". Add `<meta charset="utf-8">` as the first thing in `<head>`
   and make sure the file is saved as UTF-8 (or use `&middot;`). Check every non-ASCII character.
2. **Sail signs unreadable** (`svg/ship-*.svg` and the inline copies in `index.html`): at display
   size the ear reads as "9"/"P", the brain as "@" or a ball, the growth curve as a thin squiggle,
   the eye is tiny. Make the sails a little bigger if needed (keep the ships' flat style and
   proportions) and make every sign fill most of the sail:
   - ear: SOLID dark silhouette — tall rounded outer rim, wider at the top, a distinct rounded lobe
     at the bottom, a visible notch on the front edge, one curved inner fold cut out in sail colour.
     It must not resemble 9, P, ?, @, e, 6, C.
   - brain: a clearly lobed outline (bumpy cloud-like top edge, a short stem at the bottom), filled
     or thick-stroked, not a circle.
   - growth curve: a bold rising curve from lower left to upper right with a small baseline and
     upright axis, stroke at least 2 px at display size.
   - eye: larger almond with a solid iris.
3. **Beam** (`svg/beam.svg` / `index.html`): restore old C's beam size, reach and brightness
   exactly; keep only the softened edge.
4. **Small differences from old C** (`index.html`): add the gold glow dot at the end of each card
   gauge; bring the wordmark and card title sizes back to old C's; make "30%" upright like old C;
   ship labels back to old C's size; let as much of the harbour painting show as in old C; wave bands
   as light as in old C.

Same hard rules. Write only inside `icons-c-flat/`. Do not delete files or stop processes.
Append `## Round 2` to `NOTES.md`.
