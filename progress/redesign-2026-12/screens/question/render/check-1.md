Verdict: PASS WITH FIXES

Scripts: check_question.py PASS (min text 5.57 dark / 5.91 light; controls 4.2 / 3.82). check_warm.py runs, prints min text 6.33 dark / 4.88 light, no failure shown.

Part A (lamps, r3 vs r2, zoomed)
- Halo: two clean concentric rings, no hatching. LANDED. But the rings now float above-left of the flame, detached, like a coin or bubble; flame sits beside them. Reads as "ring + flame", not a halo round the flame.
- New lamp: lip is a little more upturned, body a touch fuller. Barely different from r2 at 36 px; still reads slightly teapot-like. PARTIAL.
- Started flame: clearly bigger and fuller. LANDED.
- Regression: none seen in rows (row lamps unchanged).

Part B
1. Calm/readable: serif stem and explanation at ~720 px, about 70 chars a line, generous leading. Explanation split into paragraphs, bold lead, table, objective. No decoration behind text. PASS. Explanation is still long but scannable.
2. Controls: marker pens, Clear all, strike buttons, Check answer / Skip / Flag / back, confidence trio, Explain, objective, note, report, bank tags, source all present with vQuiz wording. Wrong pick "x Your answer - Wrong", right "check Correct answer": icon+word, OK. Gaps: verdict line "Not quite - the answer is C" has no icon (vQuiz draws one); "Explain this answer" lacks the lamp icon; "Read the notes" row absent (theory locked, acceptable).
3. Figure: between stem and options, 216 px wide, inside column. Readable but small for a clinical photo. Fine, could grow.
4. Exam: no Check answer, no verdict/confidence/explanation, Next / Flag / back / "13 unanswered" / Hand in, clock 12:40 shown. PASS. Marker "Clear all" hidden in exam; confirm that matches vQuiz.
5. iPad portrait stacks cleanly, targets large, not squeezed. Landscape OK. Light theme OK, contrast fine.
6. Family match: same header, buttons, tags, gold diamond hairline. No emoji. PASS.

Raw ids: only "infection-rash", shown in the reading head AND again as a tag at the foot (twice).

Fixes, most noticeable first
1. Laptop unanswered/light: "Skip ->" wraps onto two lines in the action card, and the three buttons look cramped. Widen card or stack.
2. Option marker text "Your answer - Wrong" / "Correct answer" wraps to two lines inside the option on laptop. Give it room or nowrap.
3. Chapter display name for "infection-rash" (known).
4. Add the missing icons: verdict, Explain lamp.
5. Figure a little bigger.
6. Lamps: put halo rings round the flame; deepen new-lamp wick lip and body.
