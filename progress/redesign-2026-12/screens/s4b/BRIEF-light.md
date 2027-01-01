# S4b — full light mode with a switch (builder brief)

ROUTE-OK: this is a mechanical edit across 26 Claude-built pages plus the kit. Figma's cap is spent and the owner wants speed.

## What the owner asked (2027-01-01)
"full light mode with a switch". Every screen must get a light version, plus a switch between light and dark.

## Palettes
There are four, all already defined; invent no colours.

| Mode | Answer and exam screens (default body) | Browse screens (`body.warm`) |
|---|---|---|
| Dark (default) | marble dark: `system/tokens.css` plus `screens/question/tokens-marble.css` `:root` | warm dark (brown): the dark block of `screens/subject/warm/tokens-warm.css` |
| Light | marble light: the `:root[data-theme="light"]` blocks in those same two files, which the pages already link | parchment: the light block of `tokens-warm.css` |

Light mode is switched by `data-theme="light"` on `<html>`, the same mechanism the real app uses.

## Work
1. **`kit.css`.** Right now `body.warm` holds the parchment (light) values.
   - Restore the warm **dark** values in `body.warm`. Take them from the dark `:root` block of `tokens-warm.css`, keep `--primary: #4074AB` and `--on-primary: #F6F7F8`, and keep the restated state colours.
   - Put the parchment values in `:root[data-theme="light"] body.warm`: light state colours, `--primary: #355E79`, `--on-primary: #FFFFFF`.
   - Make sure the marble light block actually wins on non-warm pages. Check that nothing in `kit.css` re-declares marble tokens at a higher specificity.
   - Set `color-scheme: light` under `:root[data-theme="light"]`.
   - Check every kit, exam, theory, shell-a and shell-b rule for colours that only work dark: text on a fixed dark fill, shadows, dimmed overlay backdrops and the like. Each must use tokens that flip.
2. **The switch.**
   - Add a small quiet button to the top bar, just left of "Review due 38". Its label is plain text, "Light" or "Dark": the mode you would switch TO. Give it `aria-pressed` and a title. No emoji.
   - The gate pages have "Light theme" already. Replace it with the same switch.
   - Write `theme.js`: a classic script, no modules, about 15 lines.
     - On load, it reads `localStorage['wardround.theme']` (`'light'` or `'dark'`) and sets `data-theme`.
     - The button toggles the mode and saves it.
   - So the first paint is never wrong, also add to every page's `<head>`, before the stylesheets, a one-line inline script that sets `data-theme` from that same key.
   - A URL hash `#light` must force light mode; the renderer uses this.
3. **Every page gets both.** Edit the 26 `*-laptop.html` pages in `screens/s4b/`. If a group generator exists in the scratchpad (`C:\Users\Alfa388\AppData\Local\Temp\claude\s\886939981638\scratchpad\gen_exam.py` and others), edit the pages directly and do NOT re-run it.
4. **Check script.**
   - Every page has the switch, links `theme.js`, and has the head script.
   - No loose hex outside token blocks.
   - Every var used is defined in both modes.
   - Body-text contrast is at least 4.5:1 for the `--tx-primary`/`--bg` and `--tx-muted`/`--fill-surface` pairs in all four palettes. Compute it.

## Finishing
- Write scope: `screens/s4b/` only. Never open `app/` or `Semester 8/`.
- Do not render and do not commit.
- Stop by 45 tool calls.
- Report in 8 lines or fewer.
