# S4 batch 2 — round 1

Static design data awaiting human review. Source checks only: no rendering, screenshots, browser, network, git, app access, or scan copying. Run `python -B build_exam.py`, then `python -B check_exam.py` from this directory. Both scripts write only here. All 14 requested pages are generated from the supplied JSON, with source pointers on real names, counts and stems. The checker resolves those pointers independently and checks generated pages against a fresh in-memory build.

## Layout and palette decisions

- System tokens load first, then the approved marble or warm overrides. No new palette values. Shared exam.css holds geometry only. Marble uses Egyptian blue primary actions; warm browse pages retain the approved gold actions. All dialog actions are marble blue with one primary.
- Header, button, tag geometry and font families follow the approved sources. One hairline and diamond per header; no painting or strip. Fonts remain local fallbacks. No rendering was used to judge the attached reference images.
- Module colour is still missing: neither system nor palette token files define a module hue, and the app's hex values (one purple) were not copied. Open question for the parent. Module icons are present (see Round 2).
- Score hero: 80px display type, target stroke icon at 75%, right-out-of wording. Session score adds “Correct answers” to remove any reliance on colour. Weak rows use explicit percentages; early rows use an em dash under “Too early to tell”. Due states use words and lucky guesses use target icons with accessible labels.
- Stroke SVG construction follows icon() in the approved question builder. The existing verdict function is extracted without executing the other builder. Additional target/hourglass/amphora/laurel/play paths share its 24-unit viewBox, 1.5 stroke and round joins. No figures or people are drawn.
- Desktop canvas 1440px, 64px side margins, content max 1120px. Portrait canvas 820px, 32px side margins, minimum height 1180px. Portrait stats become two columns, modules and lengths one column, session result one column. Long pages scroll; they are not compressed to one viewport.
- All buttons have white-space:nowrap; row copy is a deliberate two-line clamped child, with metadata separately below. Buttons and touch targets have a CSS minimum 48px height / 44px width. Deck rows minimum 100px, weak rows 92px, wrong rows 88px. Exact font widths and visual clipping await rendering by the owner; no pixel measurement is claimed.
- Dialog width 580px desktop / 640px portrait, within 32px viewport gutters. Topic sheet width 1120px, scrollable at viewport height minus 64px. Two-column group list with the second group expanded. Sources retain JSON bank counts even when one is off, matching mockAdjust (counts are not filtered by source selection).
- Scrim is the token background at 82% opacity, without blur. Backdrops are inert and hidden from accessibility navigation. Hand-in and score reuse the approved laptop-exam body and question.css. Only image URL rebasing and JSON-driven stem/chapter substitution occur. Existing clinical image remains a local reference, never copied. The approved backdrop markup retains its supplied image description and answer options; it is outside the newly generated content provenance inventory.
- No application behaviour is added: controls are static specimens. Production focus trapping, navigation and filtering belong to implementation. Reset deck, Whole deck, per-module All, and both module/source selectors remain even when apparently redundant.

## Specimen numbers and consistency

The JSON note identifies real names, stems, banks and pools; scores, due dates and answer counts are specimen. All real displayed values are read by the builder, never typed as names in templates.

- Selected pool 4600 is explicitly specimen. Partial chapter/source selection means it is not a sum of module pools. Neuropsychiatry's selected 20 chapters and 1 source are specimen; total chapters and source count come from JSON.
- Header due 38 and approved exam backdrop state are inherited specimens. Score 75%, 15/20, 23 min 41 s, 2 blank; hand-in 3 unanswered; session 14/18, 4 wrong, 2 skipped, 23 minutes are requested independent states.
- Deck stats 5/9/2/1, per-module due split 3 and 2, first row in each module a lucky guess, remaining rows in 3d are specimens. Module counts equal JSON deck lengths (5 and 4).
- Ranked rows use answered/wrong pairs 8/5, 13/7, 11/5, 13/5, 7/2, producing rounded 38/46/55/62/71%. Early rows have 3 and 2 answers. Totals are real JSON chapter totals.
- Drill total is 24, the sum of the wrong counts in the five ranked rows. It replaces the 19 first asked for, which could not be true with those five percentages.

## Source function and wording inventory

The checker contains exact populated-state phrase lists and checks each variant. Conditional empty/unselected/time-expired branches are not placed in these populated specimens. No controls from the requested populated states are intentionally removed.

| Source | Pages | Preserved copy and controls |
|---|---|---|
| vMock | mock-setup laptop / ipad-port; topics backdrop | Exam conditions; Mock exam; complete pick/modules/clock/no-explanations/blank-counts paragraph; 1 · Choose modules; all four module chips, real pools and on/off; three subject summary buttons; 2 · Choose length; raw 4600 pool line; 10/20/40 questions; 12/24/48 minutes on the clock |
| mockAdjust | mock-topics laptop | JSON module heading; Done; Sources; every bank and real count, House off; Topics; All / None; every nonempty group chip and summed count; Show/Hide topics control for every multi-chapter group; second group's chapter chips and real counts |
| examConfirmFinish | mock-handin laptop | Hand in the paper?; 3 questions are still unanswered; full unanswered-counts-as-wrong sentence; Keep working / Hand in |
| examFinish | mock-score laptop / ipad-port | Target icon; 75%; 15 right out of 20, in 23 min 41 s.; 2 left blank, counted as wrong.; Dashboard / Go through the paper |
| examReview | no new screen | Go through the paper is retained. Reuses the question screen in production; no paper-review redesign here |
| finishSet + vResults | results laptop / ipad-port / light | Session result; 14 / 18; full waiting-for-review and skipped sentence; Continue / Return home; 23 minutes taken; Wrong answers (4); all four full JSON stems in DOM, visually clamped; Review wrong answers |
| vReview | review laptop / ipad-port / light | Spaced repetition; Review deck; complete scheduling paragraph; Due today / In the deck / Lucky guesses / Nearly retired; module filter chips; Start 5 due / Whole deck (9) / Reset deck; module count/due headings; All topics ›; N due now / All N; every deck row; literal 96-character stem prefix plus ellipsis, JSON chapter; due now / in 3d; two target icons |
| weakChapters + vWeak | weak laptop / ipad-port | Where it hurts; Weakest chapters; complete minimum-five explanation; full Drill wording; Ranked; five chapter buttons with JSON module/title/total, specimen answered/wrong/percentage; Too early to tell; two chapter buttons with counts and em dash |

Conditional branches recorded but not drawn: finishSet's zero-answers dialog; vMock's no-module/chapter/source and pool-too-small states; examFinish's Time is up prefix; vResults's no-wrong state; vReview's empty deck/nothing picked/nothing due; vWeak's nothing-to-rank/no-ranked states. Reset confirmation is a separate function and not one of the requested 14 states.

## motion / figure, decided at build

- No confetti from finishSet or examFinish.
- No Clepsydra pose, settling, jumping, or length-card Clepsydra figure. Length wording remains intact.
- No clock movement, animation, transition, lamps, painting, or decorative reading background. The backdrop clock is the approved static specimen.

## Source measurements

Contrast uses WCAG sRGB linearization and unrounded decisions; the table below rounds display to two decimals. Both themes of both families are calculated even where no light page was requested. Text threshold 4.5:1, control boundaries/focus 3:1. Decorative dividers are not control boundaries. Scrim-hidden backdrop text is not presented as readable modal content. The source checks cannot establish rendered fit, actual fallback font metrics, or accessible interaction; those await human review.

## Round 2 (FIX-1)

- Stems run through the app mdInline rule (bold); the 96 cut counts visible characters, so a mark is never split.
- Hand-in backdrop reads 3 unanswered, score backdrop 2; Mock exams is the active tab.
- Neuropsychiatry summary is one text run (no double spaces).
- Weakest chapters bands are words: Strong 80 and up, Shaky 60 to 79, Weak below 60 (the accColor thresholds).
- Module icons are the signs from the approved home sails, in the text colour, on setup chips, sheet heading, deck filter chips and deck group headers. Ear and brain are small at 20px.
- due now: hourglass, bold, 2px accent border. in 3d: thin muted border.
- Length cards carry a plain hourglass icon; module cards are one row each.
- Warm rows use --line-subtle, as the approved subject cards do (its chapter rows use --line-control, so that boundary is not held to 3:1 here).
- Rendered with ../../page.ps1 as render/r2-*.

<!-- source-report -->
## Source check results

```json
{
  "pages": 14,
  "source_fields": 209,
  "buttons": 297,
  "contrast_pairs": 96,
  "contrast_failures": 0,
  "rendered": false
}
```

| Family | Theme | Foreground | Background | Ratio | Minimum | Role |
|---|---|---|---|---:|---:|---|
| marble | dark | --tx-primary | --bg | 14.78 | 4.5 | text |
| marble | dark | --tx-primary | --fill-surface | 13.12 | 4.5 | text |
| marble | dark | --tx-primary | --fill-hover | 10.93 | 4.5 | text |
| marble | dark | --tx-primary | --fill-pressed | 9.71 | 4.5 | text |
| marble | dark | --tx-primary | --fill-selected | 9.46 | 4.5 | text |
| marble | dark | --tx-muted | --bg | 10.02 | 4.5 | text |
| marble | dark | --tx-muted | --fill-surface | 8.90 | 4.5 | text |
| marble | dark | --tx-muted | --fill-hover | 7.42 | 4.5 | text |
| marble | dark | --tx-muted | --fill-pressed | 6.59 | 4.5 | text |
| marble | dark | --tx-muted | --fill-selected | 6.42 | 4.5 | text |
| marble | dark | --tx-accent | --bg | 7.89 | 4.5 | eyebrow / header |
| marble | dark | --tx-accent | --fill-surface | 7.01 | 4.5 | eyebrow / header |
| marble | dark | --line-control | --bg | 6.47 | 3 | control boundary |
| marble | dark | --line-control | --fill-surface | 5.75 | 3 | control boundary |
| marble | dark | --line-control | --fill-hover | 4.79 | 3 | control boundary |
| marble | dark | --line-control | --fill-pressed | 4.25 | 3 | control boundary |
| marble | dark | --line-control | --fill-selected | 4.14 | 3 | control boundary |
| marble | dark | --line-focus | --bg | 6.41 | 3 | focus |
| marble | dark | --line-focus | --fill-surface | 5.69 | 3 | focus |
| marble | dark | --tx-on-brand | --blue | 4.55 | 4.5 | primary text |
| marble | dark | --tx-on-brand | --fill-gold-hover | 4.68 | 4.5 | primary text |
| marble | dark | --tx-on-brand | --fill-gold-pressed | 4.88 | 4.5 | primary text |
| marble | dark | --tx-primary | --fill-endpoint | 9.13 | 4.5 | source chip |
| marble | dark | --tx-primary | --fill-self | 9.13 | 4.5 | source chip |
| marble | dark | --line-control | --fill-endpoint | 4.00 | 3 | source boundary |
| marble | dark | --line-control | --fill-self | 4.00 | 3 | source boundary |
| marble | light | --tx-primary | --bg | 12.04 | 4.5 | text |
| marble | light | --tx-primary | --fill-surface | 12.96 | 4.5 | text |
| marble | light | --tx-primary | --fill-hover | 11.26 | 4.5 | text |
| marble | light | --tx-primary | --fill-pressed | 10.30 | 4.5 | text |
| marble | light | --tx-primary | --fill-selected | 10.97 | 4.5 | text |
| marble | light | --tx-muted | --bg | 6.78 | 4.5 | text |
| marble | light | --tx-muted | --fill-surface | 7.30 | 4.5 | text |
| marble | light | --tx-muted | --fill-hover | 6.35 | 4.5 | text |
| marble | light | --tx-muted | --fill-pressed | 5.81 | 4.5 | text |
| marble | light | --tx-muted | --fill-selected | 6.18 | 4.5 | text |
| marble | light | --tx-accent | --bg | 5.66 | 4.5 | eyebrow / header |
| marble | light | --tx-accent | --fill-surface | 6.09 | 4.5 | eyebrow / header |
| marble | light | --line-control | --bg | 4.01 | 3 | control boundary |
| marble | light | --line-control | --fill-surface | 4.32 | 3 | control boundary |
| marble | light | --line-control | --fill-hover | 3.75 | 3 | control boundary |
| marble | light | --line-control | --fill-pressed | 3.43 | 3 | control boundary |
| marble | light | --line-control | --fill-selected | 3.65 | 3 | control boundary |
| marble | light | --line-focus | --bg | 5.97 | 3 | focus |
| marble | light | --line-focus | --fill-surface | 6.42 | 3 | focus |
| marble | light | --tx-on-brand | --blue | 6.55 | 4.5 | primary text |
| marble | light | --tx-on-brand | --fill-gold-hover | 5.81 | 4.5 | primary text |
| marble | light | --tx-on-brand | --fill-gold-pressed | 7.88 | 4.5 | primary text |
| marble | light | --tx-primary | --fill-endpoint | 10.18 | 4.5 | source chip |
| marble | light | --tx-primary | --fill-self | 10.20 | 4.5 | source chip |
| marble | light | --line-control | --fill-endpoint | 3.39 | 3 | source boundary |
| marble | light | --line-control | --fill-self | 3.40 | 3 | source boundary |
| warm | dark | --tx-primary | --bg | 15.04 | 4.5 | text |
| warm | dark | --tx-primary | --fill-surface | 13.64 | 4.5 | text |
| warm | dark | --tx-primary | --fill-hover | 11.37 | 4.5 | text |
| warm | dark | --tx-primary | --fill-pressed | 10.29 | 4.5 | text |
| warm | dark | --tx-primary | --fill-selected | 11.11 | 4.5 | text |
| warm | dark | --tx-muted | --bg | 10.58 | 4.5 | text |
| warm | dark | --tx-muted | --fill-surface | 9.59 | 4.5 | text |
| warm | dark | --tx-muted | --fill-hover | 8.00 | 4.5 | text |
| warm | dark | --tx-muted | --fill-pressed | 7.23 | 4.5 | text |
| warm | dark | --tx-muted | --fill-selected | 7.81 | 4.5 | text |
| warm | dark | --tx-accent | --bg | 10.06 | 4.5 | eyebrow / header |
| warm | dark | --tx-accent | --fill-surface | 9.12 | 4.5 | eyebrow / header |
| warm | dark | --line-control | --bg | 6.79 | 3 | control boundary |
| warm | dark | --line-control | --fill-surface | 6.16 | 3 | control boundary |
| warm | dark | --line-control | --fill-hover | 5.13 | 3 | control boundary |
| warm | dark | --line-control | --fill-pressed | 4.65 | 3 | control boundary |
| warm | dark | --line-control | --fill-selected | 5.02 | 3 | control boundary |
| warm | dark | --line-focus | --bg | 7.57 | 3 | focus |
| warm | dark | --line-focus | --fill-surface | 6.87 | 3 | focus |
| warm | dark | --tx-on-brand | --gold | 8.42 | 4.5 | primary text |
| warm | dark | --tx-on-brand | --fill-gold-hover | 10.11 | 4.5 | primary text |
| warm | dark | --tx-on-brand | --fill-gold-pressed | 7.31 | 4.5 | primary text |
| warm | light | --tx-primary | --bg | 12.45 | 4.5 | text |
| warm | light | --tx-primary | --fill-surface | 13.61 | 4.5 | text |
| warm | light | --tx-primary | --fill-hover | 11.48 | 4.5 | text |
| warm | light | --tx-primary | --fill-pressed | 10.28 | 4.5 | text |
| warm | light | --tx-primary | --fill-selected | 11.58 | 4.5 | text |
| warm | light | --tx-muted | --bg | 7.44 | 4.5 | text |
| warm | light | --tx-muted | --fill-surface | 8.13 | 4.5 | text |
| warm | light | --tx-muted | --fill-hover | 6.86 | 4.5 | text |
| warm | light | --tx-muted | --fill-pressed | 6.14 | 4.5 | text |
| warm | light | --tx-muted | --fill-selected | 6.92 | 4.5 | text |
| warm | light | --tx-accent | --bg | 5.91 | 4.5 | eyebrow / header |
| warm | light | --tx-accent | --fill-surface | 6.46 | 4.5 | eyebrow / header |
| warm | light | --line-control | --bg | 4.63 | 3 | control boundary |
| warm | light | --line-control | --fill-surface | 5.06 | 3 | control boundary |
| warm | light | --line-control | --fill-hover | 4.27 | 3 | control boundary |
| warm | light | --line-control | --fill-pressed | 3.82 | 3 | control boundary |
| warm | light | --line-control | --fill-selected | 4.30 | 3 | control boundary |
| warm | light | --line-focus | --bg | 5.56 | 3 | focus |
| warm | light | --line-focus | --fill-surface | 6.08 | 3 | focus |
| warm | light | --tx-on-brand | --gold | 8.42 | 4.5 | primary text |
| warm | light | --tx-on-brand | --fill-gold-hover | 10.11 | 4.5 | primary text |
| warm | light | --tx-on-brand | --fill-gold-pressed | 7.31 | 4.5 | primary text |
