# S4 batch 1 — Pediatrics subject page

Static design mock awaiting human review. Source checks only; no browser rendering or visual-fit claim. No app data was opened. No app files, Semester 8 files, git, network, or processes were changed.

## Deliverables and layout

- `laptop.html`: 1440px-wide full document, 64px side margins. Home wordmark/navigation/due-count arrangement on a flat background. Title and overall progress sit side by side, followed by paired paper action cards, shared actions, source controls, and the complete chapter catalogue.
- `ipad-landscape.html`: intended viewport 1180 × 820, with vertical document scrolling. 40px side margins; paired action cards wrap their buttons as needed. Chapter rows retain title, progress, and theory columns.
- `ipad-portrait.html`: intended viewport 820 × 1180, with vertical document scrolling. 32px side margins. Navigation moves to its own line, progress sits below the title, paper action cards stack, shared actions and bank controls form two-column grids, and theory status moves below chapter title/progress. No scaling transform.
- `subject.css`: shared component styling, referring directly to `../../system/tokens.css`. No local token copies or custom-property definitions. Existing card, chapter, primary/secondary/quiet button, gauge, bank chip, disabled, focus, and locked-marker treatments are composed into these layouts. Only layout structure is new.
- Local font fallbacks only. No images, painting, emoji, translucent layers, shadows, or downloaded resources. Radius tokens resolve to 2/6/12px.
- `build_subject.py` regenerates the three static HTML files from this folder's `ref/modules.js`. It does not load application code or data. `check_subject.py` writes `source-checks.json`.

## Feature inventory and sources

Line numbers below refer to `app/js/render.js` read for this brief.

| Feature | Source | Placement |
|---|---|---|
| Dashboard return, subject title, question/answered totals and accuracy | 294–301 | Above catalogue, in the title/progress area |
| Saved mock resume entry, conditional on a saved mock | 77–82 | Open saved mock exam beside Dashboard; this mock depicts the saved state |
| Available source-bank buttons and per-bank counts | 303–321 | Source row with all four approved bank tags |
| Multi-bank selection and Show all reset | 308–323 | All four explicitly selected, `aria-pressed="true"`, plus Show all. An explicit nonempty selection containing all four IDs is a valid live state and displays the reset |
| Shared questions counted in every applicable bank | 313–316 | Source explanatory line; counts may exceed unique question total |
| Practise all split by Paper 1 / Paper 2 | 327–343 | Two paper cards with independent gold actions and counts |
| Unanswered split by paper, omitting answered questions | 344–350 | Secondary action in each paper card |
| Topic selection; practice excludes deselected chapters | 328, 351–357 | All topics control alongside shared actions |
| Paper headings and real group ordering | 360–364 | Full catalogue: Paper 1, Paper 2, then the untagged Model Final Exams group |
| Chapter start action, question count and answered count | 365–375 | Full-width chapter buttons with answered fractions and flat progress bars |
| Chapter accuracy, including untouched state | 366–374 | Explicit accuracy text or Not started; progress and accuracy are separate |
| Per-chapter Continue / Restart labels | 369–372 | Normal Development shows Continue; first model final exam shows Restart |
| Empty chapter disabled state | 370–375 | Mental Health sample row, greyed with zero questions and progress unavailable |
| Theory availability and lock | 3, 141–146; `ref/modules.js:33` | Disabled Theory · soon action and muted Theory · Locked status on every chapter |
| Review deck entry and due count | 165–166 | Shared action and matching header due count |
| Mock exam entry | 171 | Shared action; no new subject-specific mock-generation flow implied |

The live `vModule` itself has no per-chapter theory buttons. The brief requests theory availability on each row, so it is a noninteractive status reflecting the existing global lock, not a new reading action. The supplied reference has `LOCKED_MODULES = []` and `THEORY_LOCKED = true`: no chapter is falsely presented as independently locked. The approved locked-marker treatment is used for theory; the actual question rows remain available unless empty. No invented unavailable chapter was appended.

The live source-filter empty state and topic-picker overlay are conditional states, not additional screens in this batch. The shown state has all topics and all four banks selected. No new search, sorting, downloading, chapter locking, or study-mode controls were added. Static buttons intentionally have no handlers.

## Chapter source and sample data

`ref/modules.js:353–442` supplies Pediatrics, its 22 groups, paper tags, and 60 chapter ID/name tuples. All names, group names and order are preserved, including spelling and capitalization. Model Final Exams has no paper tag and is excluded from both paper practice pools.

All question counts, bank counts, answered counts, accuracy, progress, due counts, resume markers, saved-mock presence, and the Mental Health empty state are SAMPLE DATA, not live availability or student records. Subject count is 2,879; answered count is 668; displayed overall progress is rounded to 23%. Per-paper action counts are calculated from the displayed chapter counts and exclude Model Final Exams. Chapter progress bars use answered/total, rounded to whole percentages. Restart depicts a finished prior session; it does not imply every bank question was answered. The sample bank totals overlap intentionally.

## Token fix

Only `--fill-self` changed in the shared token file, once per theme. Round 3 in `../../system/NOTES.md` records muted-teal text contrast: dark primary/muted 9.56:1 / 4.76:1; light 14.34:1 / 6.17:1. All exceed 4.5:1 by calculation. Earlier system swatch captions and its generator remain outside this brief's write scope; see the Round 3 caveat before regenerating that board.

## Source checks and limits

Run offline from the workspace root:

```
python progress/redesign-2026-12/screens/subject/build_subject.py
python progress/redesign-2026-12/screens/subject/check_subject.py
```

All three HTML files passed strict UTF-8 decoding, charset-first head checks, balanced element checks, unique IDs, and 60 unique chapter IDs. Every CSS `var()` reference is defined in the linked tokens. HTML/CSS contain no colour literals, external resources or script tags. All interactive elements are buttons; the iPad `.touch button` rule specifies a 48px minimum height and the base rule a 44px minimum width. These are source-level declarations, not measured rendered targets. Long rows grow rather than clip. Full-page scrolling is intentional at both iPad viewport sizes.

Human review remains for wrapping, total page density, intended font metrics, viewport fit, touch ergonomics, and overall appearance. Nothing was rendered. No requested entry point was left unplaced; conditional overlays and navigation destinations are outside this static subject-page batch.

## Round 2

Rebuilt laptop.html, ipad-landscape.html and ipad-portrait.html through build_subject.py. This section supersedes the earlier layout, theory, sample-total and colour descriptions where they differ.

- Added Open saved mock exam immediately beside Dashboard, before the subject title, on all three pages. The mock explicitly depicts a saved mock existing. Source caveat: current render.js lines 80-82 gate this entry on home/mock views and hasSavedMock(); its placement on this subject mock follows the owner's explicit fix-round instruction.
- Theory availability is stated once under Chapters: locked for all chapters. Removed the 60 identical row statuses and redundant footer; the disabled Theory action remains. Chapter rows now use title and progress columns on every layout.
- Kept all 22 groups and 60 chapter IDs/names in their original order. The seven single-chapter groups have one chapter row without a separate heading; multi-chapter groups retain headings.
- Sample progress now has 37 distinct rounded percentages: untouched chapters, varied partial progress and four complete chapters. Accuracy varies independently. Overall accuracy is weighted by answered counts. Sample totals are 1,206 / 2,879 answered (42%); paper unanswered counts are calculated from the same rows. All counts, accuracy, completion, saved-mock presence and availability states remain illustrative data awaiting human review.
- Self assessment now uses dark #104044 and light #A9DDD5, with stronger blue-green chroma than the preceding muted grey-teal. Endpoint remains dark #3B3A31 / light #F2EAD7. Calculated primary/muted text contrast: dark 9.09:1 / 4.53:1; light 12.01:1 / 5.16:1. Fill-to-Endpoint luminance ratios are 1.00:1 dark and 1.25:1 light: the dark separation is deliberately chromatic, not a claim of luminance separation. Distinct bank text labels remain present. Visual distinction awaits human review.
- Extended check_subject.py with checks for saved-mock placement, one theory status, heading omission for single-chapter groups, varied progress/accuracy, four completed chapters and actual-token text contrast in both themes. All three pages passed these source checks plus UTF-8, charset-first, balanced HTML, unique chapter IDs, defined variables, absence of colour literals/scripts/external HTTPS resources, and iPad 48px minimum-height declarations. Results are in source-checks.json; target dimensions are CSS declarations, not rendered measurements.

No render, git, network, deletes or app/data access. No app files were changed. Output awaits human review.
