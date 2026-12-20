# S3 — Herophilus design system

Static board awaiting human review. No rendering or visual inspection was performed. Source checks and mathematical contrast calculations only; no claim of clinical or visual verification.

## Decisions

- Read the approved icons-c-flat/index.html and all SVG sources, research-spec.md, the supplied rendered home reference and ../../../style/*.md. No network, git, app access or scanned-page handling.
- Preserved the dark palette exactly. Study screens are opaque, plain and flat. No painting, texture, blur, glow, people, faces or emoji. Textual check and cross symbols are state indicators, not emoji.
- Pair A: GFS Didot display, Literata reading, Inter UI. Local fallback fonts only; no @font-face or download. Font metrics await review when intended files are available.
- 18px/1.6 reading, 17px/1.6 stem, 20px/1.6 iPad reading; 65ch reading measure. Counts/timers have tabular-nums lining-nums. Mastery uses the 60px serif number; timers use UI type.
- Radius is exactly 2 / 6 / 12px. Spacing uses multiples of 4. Laptop buttons 40px; iPad buttons and options 48px. Checkbox and switch are labelled static specimens; product hit wrappers must be at least 44px.
- Text (--tx-*), borders (--line-*) and raised fills (--fill-*) are independent semantic families. Never substitute one for another just because their hex values coincide.
- Gold remains #CDA853 in both themes. Dark ink #12171C is selected for gold fills by calculation. Light accent text uses a dark gold-derived tone; bright gold itself is not used for light-theme text.
- Correct/wrong use the research verdigris and terracotta seeds and explicit state labels. Danger uses a strong neutral outline to reserve red for wrong answers. Grade Gain pink is a muted mixture, not a new vivid accent.
- Native-looking flat gold gauge preserves the home's fill percentage. Removed its gradient glow and changed the 3px rounding to 2px. Tally counts answers without punishing wrong outcomes.
- Tutor explanation follows the options; timed explanations wait until completion. No real clinical question or answer key is invented.
- Laptop miniature is 1440×900 at transform scale(.5), with a 720×450 wrapper. iPad is 1180×820 at .5, with a 590×410 wrapper. Both fit beside each other on the 1440px board.
- Light overrides contain custom-property declarations only. The additional .theme[data-theme="light"] selector shares exactly the root theme values so both themes appear in one static file. No component CSS is duplicated by theme.
- No shadows. Short 120/180ms token budget; reduced motion sets both durations to 0ms. No looping effects.
- Overlays are intentionally in normal document flow; no application behaviour, focus trap, persistence or modal dismissal logic is shipped.

## Home drift and corrections

| Approved source | Drift | Board |
|---|---|---|
| mastery, subject, continue | radius 10px | 12px |
| continue button | radius 5px | 6px |
| due badge, ship captions | radius 4px | 2px tags / 6px controls |
| SVG gauge track and fill | rx 3px | 2px |
| continue button | height 43px | 40px laptop, 48px iPad |
| cards | near-opaque alpha fills over painting | opaque surface |
| gauge tip | radial glow | flat endpoint |
| score | lining-nums only | tabular-nums lining-nums |

## Colour derivation

All blends are rounded per sRGB channel, not optical or linear-light blends. Contrast calculation subsequently linearises sRGB. Base seeds are the six owner colours. White is used solely as a neutral lightening endpoint for the cream, never as a standalone UI colour. The two research state seeds are #6FB48E and #E0795F. Every output colour appears in tokens.css and the board swatches.

- Dark bg/surface/primary/muted/gold/blue: exact owner colours.
- Light bg = cream → white 40%; surface = cream → white 75%; primary = dark bg; muted = dark bg → owner muted 43%.
- Light accent text = gold → dark bg 60%; dark accent text = gold.
- Subtle line = surface → primary 22%; control line = surface → primary 55%.
- Focus = blue → cream 28% dark, blue → dark bg 55% light.
- Hover/pressed: surface toward primary 5.5%/10%; disabled: surface toward muted 9%; track: surface toward primary 20% dark / 70% light.
- Gold hover = gold → cream 15%; pressed = gold → dark bg 12%.
- Selected = surface → blue 13%; correct/wrong fill = surface → corresponding state seed 10%.
- Correct/wrong foreground in light = state seed → dark bg 58%/52%; dark = original seeds.
- Endpoint: surface toward gold 18%; House: surface toward blue 18%. Grade Gain: terracotta HLS hue rotated -35 degrees toward rose, then blended into surface 22% dark / 32% light. Self assessment: gold HLS hue rotated +35 degrees toward olive, then blended into surface 14% dark / 32% light. Bank hues follow the Round 2 owner request.
- Locked marker: gold toward surface 25% dark; gold toward dark bg 40% light. Exposed page canvas uses the light background.

## Contrast ledger

Reproduce with `python build_board.py` (offline; writes only beside this script). WCAG contrast = (Llighter + 0.05)/(Ldarker + 0.05). sRGB channels use the 0.04045 threshold, division by 12.92 below it, and exponent 2.4 above it; luminance weights 0.2126, 0.7152, 0.0722. Decisions use unrounded ratios; display uses two decimals. Body text threshold 4.5:1 is applied to all text, including large text (whose minimum would be 3:1). Focus/control boundaries use 3:1. Disabled text also meets 4.5:1 voluntarily. Chips' nonessential borders and dividers are exempt; they never carry the sole indication of a control or outcome.

The ledger includes conservative text/fill combinations beyond the actual specimens so variants do not silently create unmeasured pairs. Focus is offset by 4px, adjoining the parent background/surface rather than the gold fill.

| Theme | Foreground | Background | Ratio | Required | Role |
|---|---|---|---:|---:|---|
| dark | --tx-primary #ECE5D3 | --bg #12171C | 14.35:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-surface #1B222A | 12.77:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-hover #262D33 | 11.10:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-pressed #30363B | 9.74:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-disabled #282E33 | 10.93:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-selected #26323E | 10.39:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-correct #233134 | 10.71:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-wrong #2F2B2F | 11.09:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-endpoint #3B3A31 | 9.11:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-house #2A3846 | 9.54:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-grade #462F40 | 9.60:1 | 4.5:1 | body |
| dark | --tx-primary #ECE5D3 | --fill-self #2F3A30 | 9.45:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --bg #12171C | 7.15:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-surface #1B222A | 6.36:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-hover #262D33 | 5.53:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-pressed #30363B | 4.85:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-disabled #282E33 | 5.45:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-selected #26323E | 5.18:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-correct #233134 | 5.34:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-wrong #2F2B2F | 5.52:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-endpoint #3B3A31 | 4.54:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-house #2A3846 | 4.75:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-grade #462F40 | 4.78:1 | 4.5:1 | body |
| dark | --tx-muted #A8A393 | --fill-self #2F3A30 | 4.71:1 | 4.5:1 | body |
| dark | --tx-accent #CDA853 | --bg #12171C | 8.00:1 | 4.5:1 | body |
| dark | --tx-accent #CDA853 | --fill-surface #1B222A | 7.12:1 | 4.5:1 | body |
| dark | --tx-on-brand #12171C | --gold #CDA853 | 8.00:1 | 4.5:1 | body |
| dark | --tx-on-brand #12171C | --fill-gold-hover #D2B166 | 8.77:1 | 4.5:1 | body |
| dark | --tx-on-brand #12171C | --fill-gold-pressed #B7974C | 6.48:1 | 4.5:1 | body |
| dark | --state-correct #6FB48E | --fill-correct #233134 | 5.51:1 | 4.5:1 | body |
| dark | --state-wrong #E0795F | --fill-wrong #2F2B2F | 4.69:1 | 4.5:1 | body |
| dark | --line-focus #90B0C8 | --bg #12171C | 7.92:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-surface #1B222A | 7.05:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-hover #262D33 | 6.13:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-pressed #30363B | 5.38:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-disabled #282E33 | 6.04:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-selected #26323E | 5.74:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-correct #233134 | 5.92:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-wrong #2F2B2F | 6.12:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-endpoint #3B3A31 | 5.03:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-house #2A3846 | 5.27:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-grade #462F40 | 5.30:1 | 3:1 | focus |
| dark | --line-focus #90B0C8 | --fill-self #2F3A30 | 5.22:1 | 3:1 | focus |
| dark | --line-control #8E8D87 | --bg #12171C | 5.42:1 | 3:1 | control |
| dark | --line-control #8E8D87 | --fill-surface #1B222A | 4.82:1 | 3:1 | control |
| dark | --line-control #8E8D87 | --fill-hover #262D33 | 4.19:1 | 3:1 | control |
| dark | --line-control #8E8D87 | --fill-pressed #30363B | 3.68:1 | 3:1 | control |
| dark | --line-control #8E8D87 | --fill-selected #26323E | 3.92:1 | 3:1 | control |
| dark | --gold #CDA853 | --fill-track #45494C | 4.03:1 | 3:1 | progress |
| dark | --fill-lock #A08649 | --fill-surface #1B222A | 4.58:1 | 3:1 | marker |
| light | --tx-primary #12171C | --bg #F4EFE5 | 15.73:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-surface #FAF8F4 | 16.99:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-hover #EDECE8 | 15.25:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-pressed #E3E2DE | 13.90:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-disabled #EBE9E5 | 14.87:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-selected #E8ECEE | 15.16:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-correct #ECF1EA | 15.74:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-wrong #F7EBE5 | 15.42:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-endpoint #F2EAD7 | 15.04:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-house #E0E7EB | 14.42:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-grade #F2C7D4 | 11.93:1 | 4.5:1 | body |
| light | --tx-primary #12171C | --fill-self #E1EAC0 | 14.36:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --bg #F4EFE5 | 6.76:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-surface #FAF8F4 | 7.31:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-hover #EDECE8 | 6.56:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-pressed #E3E2DE | 5.98:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-disabled #EBE9E5 | 6.39:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-selected #E8ECEE | 6.52:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-correct #ECF1EA | 6.77:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-wrong #F7EBE5 | 6.63:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-endpoint #F2EAD7 | 6.47:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-house #E0E7EB | 6.20:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-grade #F2C7D4 | 5.13:1 | 4.5:1 | body |
| light | --tx-muted #52534F | --fill-self #E1EAC0 | 6.18:1 | 4.5:1 | body |
| light | --tx-accent #5D5132 | --bg #F4EFE5 | 6.82:1 | 4.5:1 | body |
| light | --tx-accent #5D5132 | --fill-surface #FAF8F4 | 7.36:1 | 4.5:1 | body |
| light | --tx-on-brand #12171C | --gold #CDA853 | 8.00:1 | 4.5:1 | body |
| light | --tx-on-brand #12171C | --fill-gold-hover #D2B166 | 8.77:1 | 4.5:1 | body |
| light | --tx-on-brand #12171C | --fill-gold-pressed #B7974C | 6.48:1 | 4.5:1 | body |
| light | --state-correct #39594C | --fill-correct #ECF1EA | 6.77:1 | 4.5:1 | body |
| light | --state-wrong #75463C | --fill-wrong #F7EBE5 | 6.66:1 | 4.5:1 | body |
| light | --line-focus #3A5268 | --bg #F4EFE5 | 7.08:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-surface #FAF8F4 | 7.65:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-hover #EDECE8 | 6.87:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-pressed #E3E2DE | 6.26:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-disabled #EBE9E5 | 6.70:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-selected #E8ECEE | 6.83:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-correct #ECF1EA | 7.09:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-wrong #F7EBE5 | 6.95:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-endpoint #F2EAD7 | 6.78:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-house #E0E7EB | 6.49:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-grade #F2C7D4 | 5.37:1 | 3:1 | focus |
| light | --line-focus #3A5268 | --fill-self #E1EAC0 | 6.47:1 | 3:1 | focus |
| light | --line-control #7A7C7D | --bg #F4EFE5 | 3.66:1 | 3:1 | control |
| light | --line-control #7A7C7D | --fill-surface #FAF8F4 | 3.95:1 | 3:1 | control |
| light | --line-control #7A7C7D | --fill-hover #EDECE8 | 3.55:1 | 3:1 | control |
| light | --line-control #7A7C7D | --fill-pressed #E3E2DE | 3.24:1 | 3:1 | control |
| light | --line-control #7A7C7D | --fill-selected #E8ECEE | 3.53:1 | 3:1 | control |
| light | --gold #CDA853 | --fill-track #585A5D | 3.07:1 | 3:1 | progress |
| light | --fill-lock #826E3D | --fill-surface #FAF8F4 | 4.66:1 | 3:1 | marker |

## Remaining review

No unresolved design choice prevented this board. Human review still needed for overall appearance, fallback-font wrapping, intended font metrics, exact visual fit, iPad touch ergonomics and assistive-technology interaction in later implementation. No screenshot or browser rendering is claimed. The board is deliberately 1440px fixed width; phone layout is a later screen concern.

## Source check results

- variable_references: 114
- defined_tokens: 120
- missing_tokens: []
- contrast_pairs: 100
- contrast_failures: 0
- strict_utf8: True
- charset_first: True
- light_declarations_only: True
- radius_scale: [2, 6, 12]
- balanced_html: True
- unique_ids: True
- sections_per_theme: 10
- external_resources: 0
- literal_style_dimensions: 0
- rendered: False

## Round 2

- Separated Grade Gain (muted rose) and Self assessment (muted olive) in both themes. Updated the swatch ratios and full contrast ledger above.
- Corrected both miniature labels to iPad.
- Locked rows now use the surface fill with a short flat gold-muted bar and explicit muted Locked text. Empty rows retain the greyed disabled fill and no-questions wording.
- Darkened the light progress track; gold stays #CDA853. Gauge, chapter bar and tally share this token.
- Set the page canvas to the light background and made main a flow root so the page ends on light, including any exposed canvas below the final section.
- Updated the generator so subsequent offline runs retain all five fixes. Source checks only; no rendering, git, network or deletes. Visual appearance awaits human review.

| Theme | Grade primary / muted text | Self primary / muted text | Gold / track |
|---|---:|---:|---:|
| dark | 9.60:1 / 4.78:1 | 9.45:1 / 4.71:1 | 4.03:1 |
| light | 11.93:1 / 5.13:1 | 14.36:1 / 6.18:1 | 3.07:1 |

Round 2 source checks: {"balanced_html": true, "charset_first": true, "contrast_failures": 0, "contrast_pairs": 100, "defined_tokens": 120, "external_resources": 0, "light_declarations_only": true, "literal_style_dimensions": 0, "missing_tokens": [], "radius_scale": [2, 6, 12], "rendered": false, "sections_per_theme": 10, "strict_utf8": true, "unique_ids": true, "variable_references": 114}

## Round 3

Self assessment now uses muted teal in both themes, separating it from Endpoint. Only the two --fill-self declarations changed. Text contrast recalculated from the actual tokens using the WCAG sRGB luminance formula documented above.

| Theme | Primary text / Self | Muted text / Self |
|---|---:|---:|
| dark | 9.56:1 | 4.76:1 |
| light | 14.34:1 | 6.17:1 |

All four text pairs exceed 4.5:1. Earlier ledgers describe Round 2 and are superseded for Self assessment by this table. The system board?s hardcoded swatch captions and build_board.py remain outside this brief?s edit scope; regenerating that board could restore the old colours. Source checks only; appearance awaits human review.

### Round 3 follow-up - subject fix round / subject NOTES Round 2

Only the two --fill-self declarations changed again: dark #263A3A -> #104044; light #D8E9E5 -> #A9DDD5. This increases blue-green chroma while retaining the existing text tokens. Endpoint remains #3B3A31 dark / #F2EAD7 light.

| Theme | Self fill | Primary text / Self | Muted text / Self | Self / Endpoint fill luminance ratio |
|---|---|---:|---:|---:|
| dark | #104044 | 9.09:1 | 4.53:1 | 1.00:1 |
| light | #A9DDD5 | 12.01:1 | 5.16:1 | 1.25:1 |

Calculated from actual tokens by ../screens/subject/check_subject.py using the WCAG sRGB formula. All four text pairs exceed 4.5:1. Dark fill separation relies on stronger chroma and the distinct bank labels, not luminance contrast; at-a-glance appearance awaits human review. These values supersede the earlier Self tables. The prior caveat about build_board.py and hardcoded board captions still applies: neither is in scope, and regenerating the board can restore old colours. Source checks only; no rendering.
