# Herophilus redesign - research spec

Date: 2026-12-06. Sources beside every claim; [unverified] where not confirmed.

## 1. Alexandrian / Ptolemaic visual culture

Facts used (all Wikipedia unless noted):
- Sophilos mosaic, Thmuis, c. 200 BC, signed; shows Berenike II as personification of Alexandria, ship-prow crown, anchor brooch; now Greco-Roman Museum, Alexandria. https://en.wikipedia.org/wiki/Thmuis. Tessera count/material: not on page [unverified].
- Fayum portraits: late 1st c. BC to mid-3rd c. AD; wood panels, encaustic or glue tempera; frontal bust, monochrome background, graded light/shade modelling, gold leaf for jewellery. https://en.wikipedia.org/wiki/Fayum_mummy_portraits
- Scroll: read one page-width at a time, rest rolled left and right. https://en.wikipedia.org/wiki/Scroll. Column widths, margins and the title tag (sillybos/sittybos): page silent [unverified]. Dog mosaic and Pompeian/Alexandrian wall painting: not fetched [unverified].
- Pinakes: 120 volumes, six poetry + five prose classes (incl. medicine), alphabetical by author inside class; each entry gave biography, works list, opening line. https://en.wikipedia.org/wiki/Pinakes_(Callimachus)
- Pharos: built c. 284-246 BC, ~12 years, ~800 talents; square base, octagonal middle, cylindrical top, fire at night; 100+ m; fell by quakes 796-1303, remnant gone 1480. https://en.wikipedia.org/wiki/Lighthouse_of_Alexandria
- Herophilos c. 335-280 BC: human dissection, sensory vs motor nerves, duodenum, torcular; works lost; the 600-prisoner vivisection claim is disputed. https://en.wikipedia.org/wiki/Herophilos
- Motif descriptions (meander, egg-and-dart, palmette, guilloche, wave): not sourced this run [unverified]; treat the table as design judgement.

| Motif | Use in UI | Verdict |
|---|---|---|
| Meander / key | 1px-stroke divider under page titles; progress track end-caps | Yes, one weight, sparingly |
| Wave (Vitruvian scroll) | Thin rule between sections; sea-level progress bar | Yes, as a single repeat strip |
| Guilloche | Card border on reward/certificate moments only | Reward only |
| Egg-and-dart, palmette | Hero/empty-state frames | Skip in chrome (noise at small size) |
| Sillybos tag | Chapter label shape: small tag hanging off a scroll edge | Yes, core idea (sourced use [unverified]) |
| Tessera grid | Progress map (one tile = one question) | Yes, functional not decorative |
| Fayum portrait | Profile avatar frame only | Optional; no faces elsewhere |
| Papyrus texture | Any text background | Skip: hurts legibility |

Exemplars (design lessons, not copies): Sophilos mosaic (strong border + one focal emblem), Fayum portraits (calm flat ground, one subject), Pinakes (ordered catalogue as navigation), Pharos (a single vertical landmark), Greek key bands on museum catalogues [unverified].

## 2. Typography

Licence + Greek + axes confirmed from the Google Fonts repo METADATA (all OFL, self-hostable). Licence full-text page not opened; OFL label comes from METADATA [partly unverified]. URL pattern: https://raw.githubusercontent.com/google/fonts/main/ofl/<family>/METADATA.pb (literata, gfsdidot, ebgaramond, sourceserif4, inter, jetbrainsmono, ibmplexsans, gentiumbookplus, cinzel, cormorant).

Rejected: Cinzel (no Greek subset), Cormorant (no Greek subset).

| Pair | Display | Reading | Numbers/UI | Notes |
|---|---|---|---|---|
| A (recommended) | GFS Didot (Greek Font Society, static, Greek+Latin) | Literata (variable opsz 7-72, wght 200-900, Greek) | Inter (variable opsz 14-32, wght 100-900, Greek), tabular figures | Literata was drawn for long on-screen reading; Didot gives a Hellenic headline |
| B | EB Garamond (variable wght 400-800, Greek) | Source Serif 4 (variable opsz 8-60, wght 200-900, Greek) | IBM Plex Sans (variable wdth+wght, Greek) | Warmer, more bookish |
| C | GFS Didot | Gentium Book Plus (static 400/700 + italics, Greek) | Inter | Most Greek-correct body; no variable axes |
| D | EB Garamond | Literata | JetBrains Mono (variable wght 100-800, Greek) for timers only | Mono timer adds a lab-instrument feel |

Sizes and measure (judgement, anchored to sourced limits):
- Measure: 45-90 characters per line https://practicaltypography.com/line-length.html ; WCAG 1.4.8 AAA caps at 80 https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html . Set 62-70ch.
- Line height 1.5 minimum within paragraphs, paragraph spacing 1.5x line spacing (same WCAG page, AAA). Use 1.55-1.6.
- Body: laptop 18px (1.125rem) theory, 17px quiz stems; iPad 19-20px (held at arm's length, readable column ~ 640px) [sizes are design judgement, not sourced]. Apple minimum text 11pt https://developer.apple.com/design/tips
- Use font-variant-numeric: tabular-nums on timers and counts; opsz auto for Literata.
- Headline Greek caps: add letter-spacing 0.04em [judgement].

## 3. Colour from materials

Hexes are my proposals; contrast ratios computed by me (WCAG relative-luminance formula) this run, scratch script in the session scratchpad.

| Role | Dark (lamp-lit night) | ratio on bg / surface | Light (papyrus & marble) | ratio on bg / surface |
|---|---|---|---|---|
| Background | #12171C (night sea) | - | #F5EFE0 (papyrus) | - |
| Surface | #1B222A (basalt) | - | #FCF9F1 (marble) | - |
| Text | #ECE5D3 | 14.35 / 12.77 | #1F1B15 | 14.93 / 16.28 |
| Muted text | #A8A393 | 7.15 / 6.36 | #5C5648 | 6.36 / 6.93 |
| Accent (gold / bronze) | #CDA853 gold leaf | 8.00 / 7.12 | #7E5517 bronze | 5.72 / 6.24 |
| Accent 2 (Egyptian blue / sea) | #6C9BC4 | 6.11 / 5.44 | #1F4E79 | 7.55 / 8.23 |
| Correct (verdigris) | #6FB48E | 7.38 / 6.57 | #2B6646 | 5.92 / 6.46 |
| Wrong (terracotta) | #E0795F | 6.07 / 5.40 | #A23C26 | 5.70 / 6.22 |
| Focus ring | #8DB8DE | 8.62 / 7.67 | #1F4E79 | 7.55 / 8.23 |

All pairs above pass AA 4.5:1 as computed. Still to measure in the build: text on filled gold/terracotta buttons (use the darker gradient stop), muted text on any tinted option state (selected/correct/wrong fills), focus ring vs the adjacent surface at 3:1 (WCAG 1.4.11, not fetched [unverified]), and the print stylesheet. Correct vs wrong must also differ by icon/shape, not colour alone (colour-blind; WCAG 1.4.1 not fetched [unverified]). Real-material hue references (Egyptian blue, papyrus tone) were not sourced [unverified]; choices are interpretive.

## 4. Study apps: steal / skip

Sourcing is weak: mostly vendor or comparison blogs; treat as hearsay except where a primary doc is cited.

| App | Good at | Steal | Skip |
|---|---|---|---|
| UWorld | Tutor mode (explanation after each answer) vs timed mode (explanations after the test); long explanations covering every wrong option https://www.lecturio.com/blog/best-usmle-qbanks-2026-uworld-vs-amboss-vs-lecturio/ (vendor blog); highlight/strikethrough with Alt+H / Alt+S https://gradschool.uworld.com/blog/mcat-exam/keyboard-shortcuts/ | Option strikethrough, tutor/timed split, every-distractor rationale | Dense chrome |
| AMBOSS | Linked terms open a library article https://www.lecturio.com/blog/best-usmle-qbanks-2026-uworld-vs-amboss-vs-lecturio/ ; competitor blogs call it dense/cluttered https://www.iatrox.com/compare/uworld-vs-amboss | Inline term-to-theory links (we have theory chapters) | Everything on one screen |
| Anki | Space/Enter reveals; 1-4 grade; Good is 80-95% of reviews; buttons show next due interval https://docs.ankiweb.net/studying.html | Keyboard grading, interval on the button | Plain look |
| Duolingo | Milestone animations built as "power ups", timing iterated https://blog.duolingo.com/streak-milestone-design-animation/ ; misuse study: users fixate on game elements https://arxiv.org/pdf/2203.16175 ; streak anxiety / "streak creep" https://thedecisionlab.com/insights/consumer-insights/streak-creep-the-perils-of-too-much-gamification (opinion piece) | One earned celebration at real milestones | Streak pressure, mascot, loss framing |
| Brilliant | not found in this run [unverified] | - | - |

Layout decision: question screen = one column, stem + options centre (65ch), slim top bar (progress tiles, timer, exit), explanation slides in beneath after answering (tutor) with strikethrough on options; secondary tools (flag, note, calculator-type) behind one menu.

## 5. Four concepts, assessed

| Concept | Historical fact it leans on | Strength | Risk |
|---|---|---|---|
| (a) Physician's Notebook: red-chalk sketches, ink margins | Herophilos did systematic human dissection, named duodenum, torcular; his own works are lost, known via Galen etc. https://en.wikipedia.org/wiki/Herophilos . Red chalk as his actual medium: [unverified] (period-agnostic idea) | Fits explanation screens and theory margins; low chrome, calm | Sketch art must be hand-made and anatomically right; vivisection story disputed, never imply it |
| (b) Scroll Hall: scroll cabinets, title tags, Pinakes search | Pinakes: 120 volumes, classed, alphabetical, with biography and opening line https://en.wikipedia.org/wiki/Pinakes_(Callimachus) . Title tag: [unverified] | Strongest navigation metaphor: subject, chapter, search map directly to a catalogue; text-friendly | Skeuomorphic scroll unrolling can slow daily use; keep it to navigation, not reading |
| (c) Mosaic Floor: tile per correct answer | Sophilos mosaic c. 200 BC, signed, Berenike II as Alexandria https://en.wikipedia.org/wiki/Thmuis | Best reward/progress: tangible, accumulates, no streak loss; maps to chapter panels | A grid of tiles can read as a game board; keep tile tones muted; wrong answers must not leave "holes" that shame |
| (d) Pharos at Night: lighthouse brightens with mastery | Pharos c. 284-246 BC, fire lit at night, ~100+ m https://en.wikipedia.org/wiki/Lighthouse_of_Alexandria | One iconic image for the home screen; mastery as light is emotional | One asset can feel gimmicky; lighting effect must stay off reading views; single metric hides per-subject detail |

Reward rules supported by sources: gamification misuse (fixation on game elements, wasted time) https://arxiv.org/pdf/2203.16175 ; streak mechanics can displace the learning itself https://thedecisionlab.com/insights/consumer-insights/streak-creep-the-perils-of-too-much-gamification (essay). So: reward mastery, never attendance; no loss states; celebrate once per chapter, quietly.

## 6. Motion

Licences (checked this run):
- GSAP: "Standard No Charge" licence (eff. 30 Apr 2025); commercial use free including plugins; barred only for tools that compete with Webflow's visual animation builder; Webflow can amend terms. https://gsap.com/standard-license/ . Not OSI open source; licence terms can change, so pin the version and archive the licence text.
- Lenis: MIT, honours prefers-reduced-motion by default (smoothing off, jumps instant). https://github.com/darkroomengineering/lenis
- anime.js: MIT; V5 is current major. https://github.com/juliangarnier/anime
- Local copies: none found under app/js in the main tree; the version in the redesign worktree was not checked [unverified].
- Lenis smooth scroll on a long reading page is a risk for iPad and for text selection [judgement]; use only on browse views.

Reduced motion: MDN recommends defining the animation, then overriding inside @media (prefers-reduced-motion: reduce), replacing movement with fades rather than removing feedback https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

| Effect | Where | Duration / easing (judgement) |
|---|---|---|
| Tile placement (scale 0.92 to 1, fade) | After correct answer | 220 ms, ease-out; none in timed mock until the end |
| Scroll unroll (clip-path, no 3D) | Chapter open, browse only | 380 ms, ease-in-out; skip on repeat visits |
| Light sweep (one pass, opacity gradient) | Chapter complete | 900 ms, once |
| Page turn | Theory reader | Avoid; use a 150 ms cross-fade |
| Option select / explanation reveal | Quiz | 120-180 ms, no bounce |
Reading screens: nothing loops, no parallax; reduced motion = instant state change plus a 120 ms opacity fade.

## 7. Laptop + iPad fit

- Touch targets: Apple 44x44 pt https://developer.apple.com/design/tips ; WCAG AA 24x24 CSS px (2.5.8), enhanced 44x44 (2.5.5) https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html ; Material 48 dp (second-hand, via search, not the primary page) [partly unverified]. Decision: 44px minimum, 48px for answer options and primary buttons on iPad.
- Focus/control contrast: 3:1 against adjacent colours https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html . The current `--neuro` focus ring (2.71:1 dark, per project memory) fails; proposed focus ring above passes.
- Reading width: 62-70ch column, max ~680px; on iPad landscape use a two-pane layout (chapter list left ~280px, content right). Split View / Slide Over compact-width behaviour: from general knowledge, Apple HIG page did not load (JavaScript page) [unverified]; design for a 320-440px compact state anyway.
- Keyboard (laptop and iPad with keyboard), modelled on Anki https://docs.ankiweb.net/studying.html and UWorld https://gradschool.uworld.com/blog/mcat-exam/keyboard-shortcuts/ : 1-5 or A-E select option, Enter submit/next, S strike option, F flag, N note, Left/Right previous/next, ? shortcut sheet. Avoid Cmd combos that collide with the OS; Apple's keyboard HIG page did not load [unverified]. Show shortcut hints on desktop only.

## Recommendation

Build the shell as Scroll Hall (it is the only concept that organises 4 subjects, ~150 chapters and search, via the Pinakes catalogue idea, and it stays out of the way during reading), with the Mosaic Floor as the progress and reward layer (tiles per correct answer, panel per chapter; accumulation, never loss). Use Pharos at Night only as the home-screen hero light and the dark-mode mood, and Notebook only for margin notes in explanations and theory. Use Pair A type (GFS Didot, Literata, Inter), the dark/light palettes above, one motion budget (220 ms tile, 380 ms unroll, once-per-chapter sweep) and no streak mechanics. For hours of study the calm reading column matters more than the metaphor, so every theme element must be off or static on quiz, mock and theory screens.

## Could not verify
- Sillybos/title-tag specifics, papyrus column dimensions, the dog mosaic, Pompeian wall painting, motif definitions (meander, egg-and-dart, palmette, guilloche, wave).
- Sophilos mosaic tessera details; red chalk as Herophilos's medium.
- Apple HIG pages (layout, keyboards, multitasking) did not render; only the "design tips" 44pt/11pt text was read. Material 48dp second-hand.
- OFL licence text pages themselves (only METADATA labels checked).
- Brilliant; hands-on layouts of UWorld/AMBOSS (sources are vendor blogs).
- Local GSAP/Lenis/anime versions; WCAG 1.4.1/1.4.11 pages beyond non-text contrast.
- Real-material colour references; all hexes are proposals.
