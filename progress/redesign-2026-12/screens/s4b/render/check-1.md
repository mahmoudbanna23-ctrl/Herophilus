# S4b visual check 1 (1440x900, against results-r1-view.png). Fonts ignored.
No figure or girl drawn anywhere (Clepsydra slots are empty). No screen has more than one blue button. No unstyled screen.

- mock-setup: FAIL - right panel "10 / 20 / 40 questions" each wraps to two lines, reads broken; the two panels end at different heights.
- mock-topics: PASS - minor: edge of the panel behind peeks out under the overlay, bottom right.
- mock-handin: PASS
- mock-score: FAIL - right panel has a dead band above "15 right out of 20" and buttons crowd the third line; buttons move into the panel (pilot: under the medallion); no panel heading.
- review: FAIL - top bar: "Review" underline runs into the gold diamond. Warm blue button is pale with dark text (pilot: deep blue, white).
- weak: FAIL - "Ranked" panel jammed about 12px under intro and blue button; "Where it hurts" label pushes text out of line with the button; no active tab (flagged and review mark Review).
- theory-home: PASS - minor: left column empty below the paragraph.
- theory-list: PASS - minor: left column empty below "Theory" button.
- theory-doc: FAIL - gold subheads and "Src:" indented about 70-110px, floating (view and part2); the second table (part2 bottom) is wider than the text column.
- theory-book: FAIL - page and arrows sit off-centre in the right area with a large void left and right; stacked triple column heads (Disease/Agent/Incubation) clutter; progress bar touches the bottom edge.
- case: FAIL - placeholder "specimen text" / "Specimen case" on screen; title sits on the hairline, lower than other screens.
- gate-signin: FAIL - title "Herophilus" repeats the wordmark; artwork slot (ends y707) and panel (ends y578) do not align.
- gate-profiles: PASS - minor: same slot/panel bottom mismatch.
- manage-profiles: PASS
- profile-edit: FAIL - Picture row is H H E A H H P A in identical circles, pictures cannot be told apart; densest screen.
- term-picker: PASS
- empty-term: PASS - lower half empty.
- moved: PASS - sparse: one small panel, lower third empty.
- toast: FAIL - top bar has 64px margins and different nav spacing, not the pilot's 160px (comes from the iframed ../question/laptop-unanswered.html); "Flagged" toast floats mid-page beside the photo.
- flagged: FAIL - same underline/diamond collision; otherwise clean.
- jump: PASS - backdrop question layout differs from the approved question page (also mock-resume, report).
- mock-resume: PASS
- report: PASS - minor: reason rows show no radio or selection mark.
- schedule: FAIL - "specimen text" as the 3 Jan Ophthalmology topic.
- session: FAIL - "No sessions yet" column is loose text with no panel, top not aligned with the setup panel.
(results = pilot, not judged.)

## Top 5 fixes
1. Make the top bar identical everywhere: fix the question page's margins (toast), and move the Review underline or diamond so they stop colliding (review, flagged).
2. Remove placeholder text: case, schedule.
3. Unify the two palettes' primary button (same blue, white text). Flows also jump warm to marble (theory list to document); owner's call.
4. Fix layout breaks: mock-setup wrapping lengths, weak cramped panel, theory-doc indents and table width.
5. Fill or tighten weak compositions: mock-score panel, theory-book centring, session side column, profile-edit pictures.
