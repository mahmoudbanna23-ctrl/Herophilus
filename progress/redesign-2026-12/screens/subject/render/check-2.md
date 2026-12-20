# Check 2 - subject page fix round 1
Verdict: PASS WITH FIXES

1. Saved mock button: PASS. Beside Dashboard on all 3 renders and sources.
2. Fill colours: self #104044 vs endpoint #3B3A31 dark: luminance ratio 1.00, hue 185 vs 54 deg, visibly teal vs olive. Light #A9DDD5 vs #F2EAD7: ratio 1.25, hue 171 vs 42. Tag text dark 9.09 primary / 4.53 muted (thin margin), light 12.01 / 5.16. All >= 4.5. Dark difference is chroma only.
3. Theory: stated once ("Locked for all chapters"); progress varied (0%, 8%, 26%, 62%, 100%). PASS.
4. Single-chapter groups: one row, no heading. PASS. But those rows lose the group index number and spacing looks uneven (gaps differ between rows).
Regressions: all var() defined, no colour literals in subject.css/laptop.html, no overlap seen, iPad buttons 48px via --touch-control (declared, not measured).

Ranked fixes:
1. Single-chapter rows: add group number, even out row gaps.
2. Dark muted tag text 4.53 is marginal; lighten --tx-muted slightly or use primary on tags.
