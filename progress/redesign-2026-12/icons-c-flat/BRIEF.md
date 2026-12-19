# Brief — harbour home screen, style C, polish in the SAME flat style

Herophilus is a medical-exam study app being redesigned in an ancient-Alexandria look. The owner
chose the "Pharos at Night" harbour home screen in drawing style C. Reference: `ref/old-C.png`
(the screen as it stands, half size 720 x 450; full size is 1440 x 900). Background painting:
`ref/harbour-painting.png`.

A detailed, shaded re-draw was tried and REJECTED — the owner said "I prefer this style" about
old C. His ruling: **polish, same style**. Keep C's flat look and the big light beam. Nothing gets
more detailed or more painterly. Only tidy:

1. **Crisper lighthouse and ships**: clean geometry, even line weights, aligned edges, consistent
   corner treatment, same flat colour blocks (cream / blue / gold on dark) as old C. Same
   silhouettes and proportions — just cleaner.
2. **A sign on each subject's sail** (the four ships are the subject signs): ENT = an ear,
   Ophthalmology = an eye (almond + iris, no face), Neuropsychiatry = a brain outline,
   Pediatrics = a rising growth curve. Flat, single dark-ink shapes, big enough to read at the
   ship's display size. The ear MUST be a SOLID filled ear silhouette (outer rim, lobe, small
   tragus notch, inner fold cut out) — two line-drawn ears were rejected because they read as "?"
   and "@". No letters, digits or letter-like glyphs anywhere.
3. **Softer glow**: the lantern glow and the beam edge softer and smoother (no hard banding), same
   warm gold, same beam direction and size. No neon, no purple, no lens flare.

## Deliverables (write only inside this folder `icons-c-flat/`)
- `index.html`: the WHOLE home screen rebuilt at 1440 x 900 to match `ref/old-C.png` as closely
  as possible — top bar (HEROPHILUS wordmark, Home / Subjects / Mock exams / Review, "Review due 38"),
  the left "Overall mastery 30%" panel with lighthouse, beam, waves and four labelled ships, the
  right column of four subject cards with gauges and "ships arriving for review" lines (each with a
  small ship mark), and the "Continue where you left off" card with its gold button. Same texts,
  numbers, layout and colours as old C; harbour painting as the page background where old C shows it.
  Plain HTML + CSS, drawings as inline SVG or `svg/*.svg` files. No scripts, no external links,
  no web fonts (use a local serif fallback such as Georgia for the display text and the system
  sans-serif for the rest; note what font old C appears to use).
- `svg/`: each drawing as its own file too (lighthouse, beam, each ship, small ship mark, waves,
  gauge), so they can later be sent into Figma.
- `NOTES.md`: what you changed versus old C, item by item, and anything you could not match.

You cannot render in your sandbox (GPU errors last time) — do not try; we render and check it.
Hard rules: no people, faces or figures; no emoji; no letters inside drawings; palette bg #12171C,
surface #1B222A, text #ECE5D3, muted #A8A393, gold #CDA853, blue #6C9BC4. Do not delete files or
stop processes.
