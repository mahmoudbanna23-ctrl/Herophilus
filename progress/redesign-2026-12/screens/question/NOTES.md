# Question page ? FIX-1 round 2

Static specimens awaiting human review. Source checks only; no rendering, network, git or app access. All eight page files and their conditional controls remain. Question copy, options, explanation, objective, source and imgAlt remain supplied text. These controls do not implement persistence or quiz navigation.

## Marble palette and hue decisions

Load ../../system/tokens.css, then local tokens-marble.css, then question.css. Only the local palette overrides the question page. Flat cool stone surfaces, marble text, Egyptian blue actions; no veining or decoration behind reading text. Existing token names retained, including legacy fill-gold-hover / fill-gold-pressed names, whose values now carry action blue. The token file defines every variable used by question.css in both themes, including unchanged font and scale values.

Blue fill uses pale on-brand text; the calculated ledger below tests the actual normal, hover and pressed fills. Focus rings, selected option edges and the progress rule use Egyptian blue. No progress control was added to the specimens. Gold is restricted to header hairline/diamond, question number and the required Yellow pen indicator. The existing highlighted phrase uses a restrained selected fill with primary text. Wordmark is marble text.

Bank hue decisions: Endpoint is ochre, House moves from blue to olive, Grade Gain is dusty rose (not purple), Self assessment is teal. Correct is green and Wrong is coral/red, with symbols and words retained. Bank fills have separate hues from action blue; labels remain necessary identifiers. Both themes define and contrast-check all four banks, though the supplied question displays only House and Self assessment. Human review of perceptual distinction remains pending.

## Five fixes

1. DONE ? question.css: secondary buttons use intrinsic nonshrinking widths and wrapping rows; Skip takes its own row. button and summary enforce white-space:nowrap. UI scale stays 16px. Action rail remains 224px laptop / 200px landscape, sticky at 24px; portrait stacks after the article.
2. DONE ? question.css: result markers occupy their own full-width line below option text, with white-space:nowrap and no 104px cap. Option prose can still wrap independently.
3. DONE ? build_question.py: ?Maculopapular exanthems? appears in reading head and foot tag. Hard-coded for this specimen as instructed; production build reads the display name from MODULES. Sample JSON remains unchanged.
4. DONE ? build_question.py icon(): small flat 1.5px stroke icons accompany verdict (circled warning) and Explain (oil lamp). Decorative SVGs are aria-hidden, retain text labels, and inherit text colour. No emoji or illustrated people.
5. DONE ? question.css: supplied figure is 400px wide on laptop/landscape, bounded by its column; portrait uses full column width capped at 480px. Proportions and imgAlt retained. Enlarging the source cannot add image detail.

## Source acceptance and limits

Run python build_question.py then python check_question.py in this directory. The checker tests eight page/control inventories, exact question copy, chapter display name, icon presence, image rules, nowrap declarations and action reflow, token coverage, allowed radii, absence of literal CSS colours/motion, 44?48px minimum controls, and calculated WCAG sRGB contrast in both themes. Tables include normal, hover, pressed, disabled and tag surfaces. No browser or rendering is used; actual layout, font fit, icon recognition and image readability await human review.

Laptop reading font remains 18px/1.7, touch reading 20px/1.7, measure capped at 65ch. No motion. Any eventual reveal, focus or disclosure changes should be immediate. Exam clock is a static fixture. Theory/notes editors and jump overlays remain absent under the same round-1 fixture conditions. Historical warm reports and render/check-1.md are retained as previous-round records, not current palette evidence.

<!-- calculated -->

## Calculated contrast ledger

| Theme | Foreground token | Background token | Actual foreground | Actual background | Ratio | Required |
|---|---|---|---|---|---:|---:|
| dark | --tx-primary | --bg | #ECEAE4 | #15181E | 14.777:1 | 4.5:1 |
| dark | --tx-primary | --fill-surface | #ECEAE4 | #1E232B | 13.120:1 | 4.5:1 |
| dark | --tx-primary | --fill-hover | #ECEAE4 | #29313B | 10.932:1 | 4.5:1 |
| dark | --tx-primary | --fill-pressed | #ECEAE4 | #303945 | 9.715:1 | 4.5:1 |
| dark | --tx-primary | --fill-disabled | #ECEAE4 | #29313B | 10.932:1 | 4.5:1 |
| dark | --tx-primary | --fill-selected | #ECEAE4 | #263C50 | 9.463:1 | 4.5:1 |
| dark | --tx-primary | --fill-endpoint | #ECEAE4 | #493A22 | 9.132:1 | 4.5:1 |
| dark | --tx-primary | --fill-house | #ECEAE4 | #384026 | 9.047:1 | 4.5:1 |
| dark | --tx-primary | --fill-grade | #ECEAE4 | #493039 | 9.889:1 | 4.5:1 |
| dark | --tx-primary | --fill-self | #ECEAE4 | #174249 | 9.130:1 | 4.5:1 |
| dark | --tx-muted | --bg | #BDC3CC | #15181E | 10.024:1 | 4.5:1 |
| dark | --tx-muted | --fill-surface | #BDC3CC | #1E232B | 8.900:1 | 4.5:1 |
| dark | --tx-muted | --fill-hover | #BDC3CC | #29313B | 7.416:1 | 4.5:1 |
| dark | --tx-muted | --fill-pressed | #BDC3CC | #303945 | 6.590:1 | 4.5:1 |
| dark | --tx-muted | --fill-disabled | #BDC3CC | #29313B | 7.416:1 | 4.5:1 |
| dark | --tx-muted | --fill-selected | #BDC3CC | #263C50 | 6.420:1 | 4.5:1 |
| dark | --tx-muted | --fill-endpoint | #BDC3CC | #493A22 | 6.195:1 | 4.5:1 |
| dark | --tx-muted | --fill-house | #BDC3CC | #384026 | 6.137:1 | 4.5:1 |
| dark | --tx-muted | --fill-grade | #BDC3CC | #493039 | 6.709:1 | 4.5:1 |
| dark | --tx-muted | --fill-self | #BDC3CC | #174249 | 6.194:1 | 4.5:1 |
| dark | --tx-accent | --bg | #CDA853 | #15181E | 7.891:1 | 4.5:1 |
| dark | --tx-accent | --fill-surface | #CDA853 | #1E232B | 7.006:1 | 4.5:1 |
| dark | --tx-accent | --fill-hover | #CDA853 | #29313B | 5.838:1 | 4.5:1 |
| dark | --tx-accent | --fill-pressed | #CDA853 | #303945 | 5.188:1 | 4.5:1 |
| dark | --tx-on-brand | --blue | #F6F7F8 | #4074AB | 4.549:1 | 4.5:1 |
| dark | --tx-on-brand | --fill-gold-hover | #F6F7F8 | #3E72A9 | 4.679:1 | 4.5:1 |
| dark | --tx-on-brand | --fill-gold-pressed | #F6F7F8 | #3B6FA6 | 4.882:1 | 4.5:1 |
| dark | --state-correct | --fill-surface | #7BC6A0 | #1E232B | 7.837:1 | 4.5:1 |
| dark | --state-correct | --fill-hover | #7BC6A0 | #29313B | 6.530:1 | 4.5:1 |
| dark | --state-wrong | --fill-surface | #F29A88 | #1E232B | 7.330:1 | 4.5:1 |
| dark | --state-wrong | --fill-hover | #F29A88 | #29313B | 6.108:1 | 4.5:1 |
| dark | --line-control | --bg | #939DAA | #15181E | 6.471:1 | 3:1 |
| dark | --line-control | --fill-surface | #939DAA | #1E232B | 5.745:1 | 3:1 |
| dark | --line-control | --fill-hover | #939DAA | #29313B | 4.787:1 | 3:1 |
| dark | --line-control | --fill-pressed | #939DAA | #303945 | 4.254:1 | 3:1 |
| dark | --line-control | --fill-disabled | #939DAA | #29313B | 4.787:1 | 3:1 |
| dark | --line-control | --fill-selected | #939DAA | #263C50 | 4.144:1 | 3:1 |
| dark | --line-control | --fill-endpoint | #939DAA | #493A22 | 3.999:1 | 3:1 |
| dark | --line-control | --fill-house | #939DAA | #384026 | 3.962:1 | 3:1 |
| dark | --line-control | --fill-grade | #939DAA | #493039 | 4.330:1 | 3:1 |
| dark | --line-control | --fill-self | #939DAA | #174249 | 3.998:1 | 3:1 |
| dark | --line-focus | --bg | #729FCF | #15181E | 6.413:1 | 3:1 |
| dark | --line-focus | --fill-surface | #729FCF | #1E232B | 5.694:1 | 3:1 |
| dark | --line-focus | --fill-hover | #729FCF | #29313B | 4.744:1 | 3:1 |
| dark | --line-focus | --fill-pressed | #729FCF | #303945 | 4.216:1 | 3:1 |
| dark | --line-focus | --fill-disabled | #729FCF | #29313B | 4.744:1 | 3:1 |
| dark | --line-focus | --fill-selected | #729FCF | #263C50 | 4.107:1 | 3:1 |
| dark | --line-focus | --fill-endpoint | #729FCF | #493A22 | 3.963:1 | 3:1 |
| dark | --line-focus | --fill-house | #729FCF | #384026 | 3.926:1 | 3:1 |
| dark | --line-focus | --fill-grade | #729FCF | #493039 | 4.292:1 | 3:1 |
| dark | --line-focus | --fill-self | #729FCF | #174249 | 3.962:1 | 3:1 |
| dark | --tx-accent | --fill-surface | #CDA853 | #1E232B | 7.006:1 | 3:1 |
| dark | --tx-accent | --fill-hover | #CDA853 | #29313B | 5.838:1 | 3:1 |
| dark | --tx-accent | --fill-pressed | #CDA853 | #303945 | 5.188:1 | 3:1 |
| dark | --state-correct | --fill-surface | #7BC6A0 | #1E232B | 7.837:1 | 3:1 |
| dark | --state-correct | --fill-hover | #7BC6A0 | #29313B | 6.530:1 | 3:1 |
| dark | --state-correct | --fill-pressed | #7BC6A0 | #303945 | 5.803:1 | 3:1 |
| dark | --state-wrong | --fill-surface | #F29A88 | #1E232B | 7.330:1 | 3:1 |
| dark | --state-wrong | --fill-hover | #F29A88 | #29313B | 6.108:1 | 3:1 |
| dark | --state-wrong | --fill-pressed | #F29A88 | #303945 | 5.428:1 | 3:1 |
| dark | --line-focus | --fill-surface | #729FCF | #1E232B | 5.694:1 | 3:1 |
| dark | --line-focus | --fill-hover | #729FCF | #29313B | 4.744:1 | 3:1 |
| dark | --line-focus | --fill-pressed | #729FCF | #303945 | 4.216:1 | 3:1 |
| dark | --blue | --bg | #4074AB | #15181E | 3.644:1 | 3:1 |
| light | --tx-primary | --bg | #222C36 | #E9EDF0 | 12.039:1 | 4.5:1 |
| light | --tx-primary | --fill-surface | #222C36 | #F3F5F6 | 12.961:1 | 4.5:1 |
| light | --tx-primary | --fill-hover | #222C36 | #E0E6EB | 11.264:1 | 4.5:1 |
| light | --tx-primary | --fill-pressed | #222C36 | #D4DDE4 | 10.302:1 | 4.5:1 |
| light | --tx-primary | --fill-disabled | #222C36 | #E0E6EB | 11.264:1 | 4.5:1 |
| light | --tx-primary | --fill-selected | #222C36 | #D7E4F1 | 10.973:1 | 4.5:1 |
| light | --tx-primary | --fill-endpoint | #222C36 | #E9D9B8 | 10.180:1 | 4.5:1 |
| light | --tx-primary | --fill-house | #222C36 | #D7E0BD | 10.318:1 | 4.5:1 |
| light | --tx-primary | --fill-grade | #222C36 | #EBCDD6 | 9.609:1 | 4.5:1 |
| light | --tx-primary | --fill-self | #222C36 | #BFE1E4 | 10.196:1 | 4.5:1 |
| light | --tx-muted | --bg | #46525E | #E9EDF0 | 6.785:1 | 4.5:1 |
| light | --tx-muted | --fill-surface | #46525E | #F3F5F6 | 7.304:1 | 4.5:1 |
| light | --tx-muted | --fill-hover | #46525E | #E0E6EB | 6.348:1 | 4.5:1 |
| light | --tx-muted | --fill-pressed | #46525E | #D4DDE4 | 5.805:1 | 4.5:1 |
| light | --tx-muted | --fill-disabled | #46525E | #E0E6EB | 6.348:1 | 4.5:1 |
| light | --tx-muted | --fill-selected | #46525E | #D7E4F1 | 6.184:1 | 4.5:1 |
| light | --tx-muted | --fill-endpoint | #46525E | #E9D9B8 | 5.737:1 | 4.5:1 |
| light | --tx-muted | --fill-house | #46525E | #D7E0BD | 5.815:1 | 4.5:1 |
| light | --tx-muted | --fill-grade | #46525E | #EBCDD6 | 5.415:1 | 4.5:1 |
| light | --tx-muted | --fill-self | #46525E | #BFE1E4 | 5.746:1 | 4.5:1 |
| light | --tx-accent | --bg | #745818 | #E9EDF0 | 5.659:1 | 4.5:1 |
| light | --tx-accent | --fill-surface | #745818 | #F3F5F6 | 6.093:1 | 4.5:1 |
| light | --tx-accent | --fill-hover | #745818 | #E0E6EB | 5.295:1 | 4.5:1 |
| light | --tx-accent | --fill-pressed | #745818 | #D4DDE4 | 4.843:1 | 4.5:1 |
| light | --tx-on-brand | --blue | #F6F7F8 | #285B90 | 6.549:1 | 4.5:1 |
| light | --tx-on-brand | --fill-gold-hover | #F6F7F8 | #306399 | 5.809:1 | 4.5:1 |
| light | --tx-on-brand | --fill-gold-pressed | #F6F7F8 | #234F7D | 7.875:1 | 4.5:1 |
| light | --state-correct | --fill-surface | #226B47 | #F3F5F6 | 5.887:1 | 4.5:1 |
| light | --state-correct | --fill-hover | #226B47 | #E0E6EB | 5.116:1 | 4.5:1 |
| light | --state-wrong | --fill-surface | #A03E31 | #F3F5F6 | 5.949:1 | 4.5:1 |
| light | --state-wrong | --fill-hover | #A03E31 | #E0E6EB | 5.170:1 | 4.5:1 |
| light | --line-control | --bg | #677583 | #E9EDF0 | 4.009:1 | 3:1 |
| light | --line-control | --fill-surface | #677583 | #F3F5F6 | 4.316:1 | 3:1 |
| light | --line-control | --fill-hover | #677583 | #E0E6EB | 3.751:1 | 3:1 |
| light | --line-control | --fill-pressed | #677583 | #D4DDE4 | 3.431:1 | 3:1 |
| light | --line-control | --fill-disabled | #677583 | #E0E6EB | 3.751:1 | 3:1 |
| light | --line-control | --fill-selected | #677583 | #D7E4F1 | 3.654:1 | 3:1 |
| light | --line-control | --fill-endpoint | #677583 | #E9D9B8 | 3.390:1 | 3:1 |
| light | --line-control | --fill-house | #677583 | #D7E0BD | 3.436:1 | 3:1 |
| light | --line-control | --fill-grade | #677583 | #EBCDD6 | 3.200:1 | 3:1 |
| light | --line-control | --fill-self | #677583 | #BFE1E4 | 3.395:1 | 3:1 |
| light | --line-focus | --bg | #285B90 | #E9EDF0 | 5.967:1 | 3:1 |
| light | --line-focus | --fill-surface | #285B90 | #F3F5F6 | 6.424:1 | 3:1 |
| light | --line-focus | --fill-hover | #285B90 | #E0E6EB | 5.582:1 | 3:1 |
| light | --line-focus | --fill-pressed | #285B90 | #D4DDE4 | 5.105:1 | 3:1 |
| light | --line-focus | --fill-disabled | #285B90 | #E0E6EB | 5.582:1 | 3:1 |
| light | --line-focus | --fill-selected | #285B90 | #D7E4F1 | 5.438:1 | 3:1 |
| light | --line-focus | --fill-endpoint | #285B90 | #E9D9B8 | 5.045:1 | 3:1 |
| light | --line-focus | --fill-house | #285B90 | #D7E0BD | 5.114:1 | 3:1 |
| light | --line-focus | --fill-grade | #285B90 | #EBCDD6 | 4.762:1 | 3:1 |
| light | --line-focus | --fill-self | #285B90 | #BFE1E4 | 5.053:1 | 3:1 |
| light | --tx-accent | --fill-surface | #745818 | #F3F5F6 | 6.093:1 | 3:1 |
| light | --tx-accent | --fill-hover | #745818 | #E0E6EB | 5.295:1 | 3:1 |
| light | --tx-accent | --fill-pressed | #745818 | #D4DDE4 | 4.843:1 | 3:1 |
| light | --state-correct | --fill-surface | #226B47 | #F3F5F6 | 5.887:1 | 3:1 |
| light | --state-correct | --fill-hover | #226B47 | #E0E6EB | 5.116:1 | 3:1 |
| light | --state-correct | --fill-pressed | #226B47 | #D4DDE4 | 4.679:1 | 3:1 |
| light | --state-wrong | --fill-surface | #A03E31 | #F3F5F6 | 5.949:1 | 3:1 |
| light | --state-wrong | --fill-hover | #A03E31 | #E0E6EB | 5.170:1 | 3:1 |
| light | --state-wrong | --fill-pressed | #A03E31 | #D4DDE4 | 4.728:1 | 3:1 |
| light | --line-focus | --fill-surface | #285B90 | #F3F5F6 | 6.424:1 | 3:1 |
| light | --line-focus | --fill-hover | #285B90 | #E0E6EB | 5.582:1 | 3:1 |
| light | --line-focus | --fill-pressed | #285B90 | #D4DDE4 | 5.105:1 | 3:1 |
| light | --blue | --bg | #285B90 | #E9EDF0 | 5.967:1 | 3:1 |

## Control inventory by page

- **laptop-unanswered.html:** back, check, eraser, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, review-due, skip, strike-0, strike-1, strike-2, strike-3, strike-4.
- **laptop-answered.html:** back, clear, confidence-0, confidence-1, confidence-2, eraser, explanation, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, next, note, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, report, review-due.
- **laptop-exam.html:** back, eraser, flag, hand-in, jump, nav-home, nav-mock, nav-review, nav-subjects, next, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, review-due, strike-0, strike-1, strike-2, strike-3, strike-4.
- **laptop-light.html:** back, check, eraser, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, review-due, skip, strike-0, strike-1, strike-2, strike-3, strike-4.
- **ipad-land-unanswered.html:** back, check, eraser, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, review-due, skip, strike-0, strike-1, strike-2, strike-3, strike-4.
- **ipad-land-answered.html:** back, clear, confidence-0, confidence-1, confidence-2, eraser, explanation, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, next, note, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, report, review-due.
- **ipad-port-unanswered.html:** back, check, eraser, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, review-due, skip, strike-0, strike-1, strike-2, strike-3, strike-4.
- **ipad-port-answered.html:** back, clear, confidence-0, confidence-1, confidence-2, eraser, explanation, flag, jump, nav-home, nav-mock, nav-review, nav-subjects, next, note, option-0, option-1, option-2, option-3, option-4, pen-blue, pen-green, pen-pink, pen-yellow, previous, report, review-due.

Sample explanation: 3,106 Unicode characters in the JSON, 8 Markdown blocks, including one table.

Source assertions passed for eight pages. These are calculated and declared values, not rendered measurements. Human review remains required.
