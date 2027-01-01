# S4b kit: notes

## Built
- `kit.css`: font faces, top bar, gold rule and diamond, page title, panel, numbered list, buttons, medallion slot, `body.warm`.
- `parts/laurel.svg`: double ring and two mirrored flat laurel branches, `currentColor`.
- `results-laptop.html`: the Session result pilot. Stems are verbatim from `resultsWrong`, ids in `data-id`.

## Using the kit
- Load `system/tokens.css`, `../question/tokens-marble.css`, `kit.css`, in that order. Warm: `<body class="warm">`.
- The laurel is **inlined** in each HTML file, because an `<img>` cannot take the palette colour and CSS masks
  fail over `file://`. If `parts/laurel.svg` changes, re-inline it.

## Departures and readings
1. Nav position: "x about 240" would collide with a 26 px letter-spaced wordmark starting at x=160. Read as
   240 px from the content edge, so the nav starts at x=400. Compare with Figma frame 31:2.
2. "Review due 38" and "Return home" use `--line-control` for the 1 px outline; panel and dividers use `--line-subtle`.
3. Vertical positions the spec leaves open: content band starts at y=228, columns 360 + 40 gap + 720.
4. Primary button hover changes only the border; there is no primary hover token.
5. Every screen has dark and light (owner 2027-01-01): `data-theme` on `<html>`, switched by `theme.js`, saved in
   `wardround.theme`; `#light` in the address forces light. Check with `node check-light.js`.
6. Fixed 1440 px frame; no iPad layout in this round.

## Checks and open items
- Script check passed: no hex outside token blocks, all classes and variables defined, HTML and SVG parse,
  four stems match the sample data.
- **Fonts missing** in `system/fonts/` at build time (all four files). Fallbacks apply until they arrive.
- Not rendered: laurel shape, medallion fit of "14 / 18" and vertical fit still need a look.
