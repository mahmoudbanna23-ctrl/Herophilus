# Alexandria redesign (from zero) — resume here

Plan approved by the owner 2026-12-06: `PLAN.md` in this folder. Design is drawn in Figma first,
owner reviews there, building comes after (S5, its own plan).

## Owner's answers (2026-12-06)
- Scope "Everything": the `ui/next` work (stages 0-2, look C Lighthouse) is dropped as the base.
  Branch `ui/next` and worktree `..\Herophilus-ui` are kept, untouched, until he says otherwise.
- Alexandria strength: "be creative, what else can we do?" — he picks after seeing concept boards.
- Figma: design there first. Deadline: none. Commander: Opus.

## Figma
- File: "Herophilus — Alexandria redesign", key `GgU2DVDESDhPoZs2dhpBt1`,
  https://www.figma.com/design/GgU2DVDESDhPoZs2dhpBt1 (his drafts, team plan `team::1711326596679879893`).
- Seat is View on the starter plan, but writes via the connector WORK (measured 2026-12-06).
- Every `use_figma` call: load skill `figma-use` (+ `figma-generate-design` for visible design work)
  via `get_figma_skill` first; call `create_session` once per task and pass its sessionId.
- Only Claude can drive Figma (no fleet seat has the connector): Figma builders run as Claude roles
  with `ROUTE-OK: no fleet seat can drive Figma`.

## State
- S0 Figma pilot: DONE 2026-12-06. Page "00 Pilot", frame `1:2` with text `1:3`, read back by
  get_metadata. Delete the pilot page once real boards exist.
- S1 research: owner approved the 7 facets 2026-12-06 ("Go, list is right"). Dispatched to a
  Claude `researcher` (Sonnet; gateway down, Codex has no web). Output lands in
  `research-spec.md` here. DONE: 2,133 words, 24 sources, 16 [unverified]; all 13 contrast ratios
  re-computed by main chat, 0 mismatches. Font licences (GFS Didot, Literata, Inter) NOT yet opened —
  confirm before S5. Spec recommends Scroll Hall shell + Mosaic rewards; Pharos/Notebook as accents.
- S2: old `style/greek.md` git-mv'd to `style/archive/greek-2026-09.md` (not deleted). Codex terra
  drafted six new `style/*.md` (brief `briefs/style-drafts.md`), DONE one dispatch: 116-191 words
  each, 18 hex all in spec, no mojibake, Clepsydra rules read by main chat and correct; main chat
  fixed "mascots" to "new mascots (Clepsydra stays)" in never.md. Still DRAFT until owner confirms. Two Claude builders (Sonnet) drawing boards
  from `briefs/boards.md`: worker A pages 01 Notebook + 02 Scroll Hall, worker B 03 Mosaic + 04
  Pharos; progress logs `D:/scratch 2026/redesign-2026-12/boards-A.md` / `-B.md`. Vector-only
  round, no textures yet. NEXT: refuter on boards, then owner picks.
- ⚠️ STARTER PLAN CAPS A FILE AT 3 PAGES (measured 2026-12-06, createPage failed). Pilot page deleted
  to free a slot. Worker A DONE: page `3:1410` "01 Physician's Notebook" holds Notebook at y=0
  (note `4:311`, home `3:1411`, subject `4:2`, question `4:122`) AND Scroll Hall at y=1200 (note
  `6:160`, home `5:163`, subject `5:553`, question `6:86`). Fonts GFS Didot / Literata / Inter, none
  substituted. Bent: Clepsydra placeholder label 13 px; numbers are sample data.
  Later stages need more pages: plan for several files, or the owner upgrades.
- Worker B DONE: page `3:2` "03 Mosaic Floor" holds Mosaic (home `3:3`, subject `3:1540`, question
  `4:195`, note `4:302`) AND Pharos at y=1300 (label `5:2`, home `5:3`, subject `6:168`, question
  `6:340`, note `6:404`). File now has 2 pages, one slot free. Radius scale 2/6/12.
- Gate: downloading Figma screenshot PNGs via curl was DENIED by permissions (2026-12-06), so the
  checker is a separate Claude run with read-only Figma tools (base64 screenshots), report at
  `D:/scratch 2026/redesign-2026-12/boards-refute.md`. RESULT: all 4 PASS WITH DEBTS (5/6/6/6);
  question text exact on all; worst: sample numbers contradict across screens, Notebook Pediatrics
  icon reads as a figure, Mosaic/Scroll motifs need legends. Pharos note 6:404 not inspected;
  contrast judged by eye only; no wrong-answer state drawn anywhere.
- ⚠️⚠️ FIGMA MCP LIMIT: View seat (any plan, Starter included) = **20 READ tool calls per month**
  (developers.figma.com/docs/figma-mcp-server/rate-limits-access, read 2026-12-06). Writes are exempt
  ("such as create_new_file…"); `use_figma` not named — unverified. Checker hit the cap. Rule: use
  `use_figma` with inline `node.screenshot()` for checks, never get_screenshot/get_metadata.
- Fix round dispatched (Claude builder, use_figma only): Pediatrics icon + consistent numbers
  (Otalgia 19 of 46, 41%; question 20 of 46) + legends. Log `boards-fix.md` in scratch.
- OWNER RULED 2026-12-06: "Workaround first" — keep drawing in Figma, check from inside use_figma;
  if that is blocked too, ask him again (upgrade or browser drawing).
- MEASURED: fix round ran 13 `use_figma` calls with inline screenshots, NO rate-limit error, zero
  read tools. Fixed: Notebook Pediatrics icon now a growth curve (7:2); all boards Otalgia 19 of 46
  / 41% / "Question 20 of 46"; legends on Mosaic home (7:8) and Scroll home (7:9). Mosaic legend
  meanings are the builder's invention — owner to confirm. NOT re-checked by an independent run.
  Open debts: empty bottoms, 12-13 px Clepsydra labels, ragged Pharos bars, no wrong-answer state.
- Owner 2026-12-06, after seeing boards: "show me both options 1 and 2" (1 = Scroll Hall + Mosaic
  rewards, 2 = Pharos at Night) and "show me the 3 options" (strength: clean / painted outside calm
  inside / full painted). So: compare page "05 Compare", 2 rows x 3 columns, home above question.
- Paintings via /generate (Codex image, 0 cost, 1536x1024 concept size): `generated/alex-scroll-hall-night`
  and `generated/alex-pharos-harbour-night`, prompt-v1 each. Builder phase 1 makes the compare page
  with rectangles named "PAINT — scroll-hall" / "PAINT — pharos"; main chat then uploads the
  paintings into them with `upload_assets` (nodeIds) — POSTing bytes may hit the same permission
  block as the curl download; untested. Log `D:/scratch 2026/redesign-2026-12/compare-p1.md`.
- Compare page DONE (6 use_figma, no reads, no limit): page `8:2`. PAINT scroll-hall rects `9:13`,
  `9:17`, `9:19`; PAINT pharos rects `9:31`, `9:35`, `9:37`. Row 1 home/question: clean 8:3/8:1176,
  painted-outside 8:394/8:1250, full 8:785/8:1324. Row 2: clean 8:1398/8:1869, painted-outside
  8:1555/8:1933, full 8:1712/8:1997. Debt: direction-1 chapter-level tile view not drawn; radii not
  unified between scroll and mosaic panels.
- Upload: Claude's curl POST to the upload links was DENIED by permissions (2026-12-06). Owner
  chose "I'll run one command": script `D:/scratch 2026/redesign-2026-12/upload-paintings.ps1`
  (POSTs PNGs to `upload_assets` links). First run 0/6, 410 Gone (links had expired, 10 min
  life); fresh links, second run 6/6 sent. Rule: fetch links and hand the owner the Run line
  in the same turn. In-Figma check DONE (Claude Sonnet, 4 use_figma, 0 reads): all six rects
  IMAGE/FILL, right painting each, no people/text in the art, no bad crops. Home screens of the
  middle and right columns are identical BY DESIGN (strengths differ only inside: question
  screen). Debts after the pick: weak text over shelves on 8:394/8:785 (subtitle + mosaic
  legend), dim unselected options on 8:1324, Pharos painting very dark (lighthouse barely
  visible), sample numbers differ between rows (42 vs 38 due). NEXT: owner picks one of six.
- Owner 2026-12-07: "show me screen shots instead" (not the Figma link). Route that WORKS with
  no read allowance: a subagent calls use_figma with inline node.screenshot(); the images sit
  base64 in its transcript `~/.claude/projects/<proj>/<session>/subagents/agent-<id>.jsonl`;
  scratch `ext.js` pulls them out by tool_use id. Dead ends: use_figma return cap 48,000 bytes
  (base64 export too big above scale 0.15); inline screenshots flaky (5 of 12 calls returned an
  image, repeats can be stale). Six stacked images sent: `shots/1..6-*.png`. The middle
  column's question screen came back byte-identical to the clean one (8:1250 = 8:1176,
  8:1933 = 8:1869): either by design or a stale return, unconfirmed.
- OWNER PICK 2026-12-07: "I like the Harbour background but its svg drawings needs a some
  upgrades". Asked which upgrade: "Show me all three" (painted like the background / fine gold
  engraving / game icons with light). Strength (row 2 col 2 vs col 3) NOT yet asked.
  Dispatched Claude builder (Sonnet): 3 clones of 8:1712 below the compare page: A engraving,
  B painted = empty "PAINT-ICON — <name>" slots, C game icons. Log
  `D:/scratch 2026/redesign-2026-12/harbour-drawings.md`. NEXT: /generate a painted icon set
  for B's slots, owner runs upload, extract the 3 screenshots, send.
- ⚠️ BLOCKED 2026-12-07: use_figma itself now refused — "You've reached the Figma MCP tool call
  limit on the Starter plan." Nothing changed in the file. Builder's inventory of 8:1712 (ids,
  sizes; Pharos 8:1740, ships 8:1767/1775/1783/1791 = subject signs, beam 8:1728, gauges
  8:1810…) is in `D:/scratch 2026/redesign-2026-12/harbour-drawings.md`; page root 9:2 is
  4800x4816, new frames go at y=5016. Per the owner's 2026-12-06 ruling: ask him (upgrade,
  or draw outside Figma). Reset date of the limit: unknown.
- OWNER RULED 2026-12-07: "Wait for the refill" (declined: web-page drawing, Figma upgrade).
  PAUSED until use_figma works again. On resume: one cheap use_figma probe first; if it works,
  re-dispatch the harbour-drawings builder (brief = this file's 2026-12-07 pick bullet +
  inventory in the scratch log), ~8 use_figma calls; then /generate painted set for B's slots
  (Pharos, 4 ships, 4 small ship icons), owner runs upload script, extract shots, send 3 pictures.
- Probe 2026-12-08 (owner "try again"): use_figma still refused, same Starter-plan limit message.
- Probe 2026-12-14 (owner "try again"): use_figma WORKS again. Builder re-dispatched (max 10
  use_figma calls). Painted pieces via /generate (Codex, 0 cost): `generated/alex-icon-pharos`,
  `generated/alex-icon-ship` (flat #12171C background, to be cut out and put in B's slots).
- 2026-12-14 RESULT: builder made A `24:2`, B `24:162` (slots 25:130 pharos, 25:131-134 ships,
  25:135-138 mini ships), C `24:322`, then hit the limit again after 3 use_figma calls (A/C
  screenshots came from its drawing calls, half size 720x450). Codex images came back with
  TRANSPARENT backgrounds already; cut-outs `cutout-v1-*.png` in the two generated folders.
  upload_assets still worked under the limit: owner ran `upload-icons.ps1`, 9/9 sent. B
  screenshot refused (limit), so B was sent as a LOCAL preview (painting + pieces, no UI).
  Sent `shots/harbour-A/B/C-*.png`. NEXT: owner picks A/B/C; B in Figma still unseen.
  ⚠️ The Starter allowance is tiny (3 calls after a week's refill): budget every use_figma call.
- OWNER PICK 2026-12-14: "c but I think the quality needs elevation". Route: drawings are now
  made OUTSIDE Figma as SVG files (Figma allowance too small to iterate); later sent into Figma
  with upload_assets (SVG imports as editable vectors; upload still works under the limit).
  Codex gpt-6-astra, one clocked attempt (40 min), brief `icons-c/BRIEF.md`, output `icons-c/svg/`
  + `preview.html` + `NOTES.md`, log `icons-c/codex-run-1.log`. NEXT: render preview with headless
  Chrome, independent Claude check, send owner pictures. Strength (painted home only vs both) still
  not asked.
- Round 1 DONE (13 SVGs; Codex could not render). Main chat rendered `icons-c/render/*.png`
  (headless Chrome, profile `D:/scratch 2026/chrome-prof-icons`; `rm -rf` of Codex's leftover
  `.render-profile*` dirs was DENIED, they remain). Claude refuter: PASS WITH FIXES (emblems
  unreadable, ships unlit, lit-3/4 alike, grey artifacts lit-0/1, flat tower, preview layout).
  Fix round `icons-c/FIX-1.md` sent to Codex astra (log `codex-run-2.log`). NEXT: re-render, re-check, send.
- Round 2 re-check (Claude refuter): PASS WITH FIXES — levels, artifacts, layout FIXED; ENT ear
  read as a "?" (letter-like, breaks rule), ship light split invisible, tower tone still flat.
  `FIX-2.md` sent to Codex astra (log `codex-run-3.log`); renders land as `render/*-r3.png`.
  NEXT: check r3 (refuter), send owner composition-r3 + full-r3. Codex cannot render (GPU
  error in its sandbox) — main chat always renders with headless Chrome.
- Round 3 re-check: PASS WITH FIXES, no regressions; composition FIXED; still PARTLY: ENT ear
  reads as a spiral/"@", ship warm/cool split faint at 84 px, lit tower flat at display size.
  SENT to owner 2026-12-14: composition-r3, full-r3, old C. AWAITING his verdict. Diminishing
  returns from Codex text-only rounds — next round, if any, should be steered by his words.
- OWNER 2026-12-14: "fix the ear and make the lighthouse glow more" (rest approved by silence,
  not explicitly). `FIX-3.md` (ear = solid filled silhouette, not a line; glow scales with level)
  sent to Codex astra, log `codex-run-4.log`, renders `render/*-r4.png`. NEXT: check r4 (Claude
  refuter: ear reads as ear and no glyph; glow stronger, warm, no neon), send owner. Then, once he
  approves: upload SVGs into Figma (upload_assets, owner runs script), and ask the strength
  question (painted home only vs painted everywhere).
- Round 4 check: PASS WITH FIXES (all optional): ear reads as ear (faint inner "?" curl at
  84 px), glow clearly stronger and scales by level, but halo only ~1.5x lantern width and soft
  "blob" look; lit-3 halo near lit-4's. Sent owner composition-r4 + full-r4 2026-12-14. AWAITING
  his verdict. Session at step budget: resume in a fresh chat from this file.
- OWNER 2026-12-14, pasting the OLD C screenshot (`shots/harbour-C-game-icons.png`, Figma frame
  `24:322`): "I prefer this style". So the detailed SVG set in `icons-c/` (rounds 1-4) is NOT
  the direction — kept on disk, not deleted. The flat, clean C look with the big light beam wins.
  Open: whether to keep C exactly or polish it within the same flat style (asked).
- OWNER RULED 2026-12-14: "Polish, same style" — keep C's flat look and the big beam; only tidy:
  crisper ships and lighthouse, a sign on each sail (ear as SOLID silhouette — the line ear read
  as "?" / "@"; eye, brain, growth curve), softer glow. Nothing more detailed or painterly.
  NEXT (fresh chat): rebuild C as flat SVG files outside Figma (Figma allowance too small),
  match `shots/harbour-C-game-icons.png` exactly except those polish items; render with headless
  Chrome side by side with the old C; Claude refuter checks "same style, only tidier"; send owner.
- 2026-12-19 (owner: "keep going, ignore the step budget"): committed `8e93adaa` (redesign files;
  browser-profile leftovers git-ignored, not deleted). Flat polish dispatched: Codex astra, brief
  `icons-c-flat/BRIEF.md` = whole home screen rebuilt as `index.html` + `svg/` parts; render
  `icons-c-flat/render/home-r1.png`. NEXT: refuter compares with `ref/old-C.png`, send owner.
- Flat r1 check: PASS WITH FIXES — style/layout/text match, crisper shapes and soft glow DONE;
  sail signs unreadable (ear read "9"/"P", brain "@", curve a squiggle), "·" rendered "?"
  (encoding), beam weaker than old C, small size drifts. `icons-c-flat/FIX-1.md` sent to Codex
  astra; renders `render/home-r2.png` + `home-r2-4x.png`. NEXT: check r2, send owner.
- Flat r2 check: PASS WITH FIXES — encoding, eye, gauge dots, sizes, painting FIXED; ear still
  reads "?"/"f" at 1x, brain a blob/"@", beam dimmer near lantern and steeper than old C, "30%"
  old-style numerals, wave hairlines too visible. Sent owner home-r2 + sails-r2-zoom 2026-12-19.
  AWAITING his word; remaining fixes queued for a FIX-2.
- 2026-12-19: owner said "fix those three" (ear, brain, beam). FIX-2.md written; Codex astra run 3 started (log icons-c-flat/codex-run-3.log). Next: render home-r3 + sails-r3-zoom, refuter check, send.
- 2026-12-19 r3 check FAIL (render/check-r3.md): ear better but small, brain blob with S/2-like folds, beam unchanged. Beam fixed INLINE by main chat (svg/beam.svg: edge 0,212-0,304, opacity .62). FIX-3.md (ear+brain, ships +25%) sent to Codex run 4 = 2nd Codex dispatch on this job; if r4 fails -> Claude builder, never a 3rd Codex try. Render: scratchpad r3.ps1 (change r3 names to r4). Then refuter, send owner home + sails zoom.
- 2026-12-19 r4 (Codex run 4, FIX-3): check FAIL (render/check-r4.md). Beam + 70x55 ships PASS. Ear and brain inner fold read as letter C; brain cerebellum+stem looks like magnifying glass. 2 Codex dispatches failed on ear/brain -> next attempt is a CLAUDE builder (ROUTE-OK: two failed Codex dispatches), never Codex again on this. Sent owner home-r4 + sails-r4-zoom. AWAITING his word: fix ear/brain again, or keep as is. Render script: scratchpad r4.ps1 (may be wiped; pattern = headless Chrome 1x + 4x, crop 300,2340,1600,960 of 4x).
- 2026-12-19 OWNER APPROVED r4 as is ("fine") -- ear/brain C-fold accepted, no more sign fixes. Home screen look = icons-c-flat r4. NEXT: one plain question to owner -- painted home only, or painted look on every screen (strength); then S3 design system (colours, type, buttons, cards) drawn outside Figma, SVGs uploaded via upload_assets + owner's run line at the end (Figma use_figma capped).
- 2026-12-19 OWNER STRENGTH RULING: painted harbour on HOME ONLY; question, subject, reading pages plain and calm (same palette + gold, no painting). Commit 2b645997 (local; push was denied by permissions this session -- owner pushes or next session retries once). NEXT = S3 design system: brief a drawer for colours, type scale, buttons, cards, progress pieces, light+dark, laptop+iPad, as an index.html board in progress/redesign-2026-12/system/; render with headless Chrome, Sonnet refuter check, send owner pictures. Then S4 screens in batches.
- 2026-12-20 S3 board: Codex run 1 drew system/ (tokens.css, index.html, NOTES.md, build_board.py). Rendered render/board-part1..9.png (scratchpad board.ps1: 1440x16000 shot, trim, 1800px slices). Check PASS WITH FIXES (render/check-1.md). Sent owner all 9 parts. FIX-1.md (bank tag hues, iPad label, locked vs empty row, light gauge contrast, stray strip) running as Codex run 2. Next: re-render, refuter, owner verdict.
- 2026-12-20 S3 FIX-1 done (Codex run 2), check-2 PASS WITH FIXES minor: dark Self-assessment tag too close to Endpoint olive (shift teal); light gold vs card 2.12 ok while track drawn. Renders render/board-r2-part1..9. AWAITING owner's view of the board (asked 'anything you'd change?').
- 2026-12-20 Owner approved S3 board ("fine"). S4 batch 1 SUBJECT PAGE started: screens/subject/BRIEF.md (Pediatrics sample; laptop 1440, iPad landscape 1180x820, iPad portrait 820x1180; step 0 = Self-assessment tag to teal in system/tokens.css). Codex run 1 log screens/subject/codex-run-1.log. Figma: owner asked to design in Figma; answered: drawn outside (use_figma capped), uploaded into Figma at the end. Next: render 3 files (headless Chrome, sizes above, full-page for laptop), refuter, send owner.
- 2026-12-20 Subject page r1 (Codex run 2; run 1 halted on AGENTS.md app/data ban -> brief now uses screens/subject/ref/modules.js copy). Renders screens/subject/render/{laptop,ipad-land,ipad-port}-view.png + -partN (scratchpad page.ps1 <html> <w> <vh> <prefix>). check-1 PASS WITH FIXES. Sent owner 4 pictures. FIX-1 (saved-mock button, self tag chroma, theory-lock repeat + sample numbers, single-chapter groups) = Codex run 3. Skipped on purpose: jump links/group collapse (would be a new feature).
- 2026-12-20 Subject page r2 (Codex run 3) check-2 PASS WITH FIXES minor, queued: single-chapter rows lost group number + uneven gaps; dark --tx-muted on tags 4.53 (lighten slightly). Renders render/r2-*. Open question to owner: Paper 1/Paper 2 jump buttons on the long chapter list (new feature) -- unanswered. NEXT screen: question page (S4 batch 1 continues).
- 2026-12-20 OWNER on subject page r2: "feels so plain and cold". Offered 5 fixes; he said "go" = RULING: subject pages MAY carry a painted strip (amends "home only"; question + reading pages stay plain and calm). Warm version = screens/subject/warm/BRIEF.md: painted dusk strip, warm brown palette (tokens-warm.css, system tokens untouched until he approves), oil-lamp chapter states, growth-curve medallion + Greek key lines; motion at build time only. Steps: 1 painting generated/subject-pediatrics-dusk/image-v1.png -> copy to warm/art/harbour-dusk.png; 2 Codex astra run (log warm/codex-run-1.log); 3 render page.ps1 x3; 4 refuter; 5 send beside r2-laptop-view.
- 2026-12-20 Warm r1: painting generated/subject-pediatrics-dusk/image-v1.png (2172x724, sent owner). Codex run 1 built warm/ (tokens-warm.css, warm.css, build_warm.py, check_warm.py, svg lamps/meander/medallion). Renders warm/render/{laptop,ipad-land,ipad-port}-*. check-1 FAIL: meander hidden (CSS mask blocked on file://), lamps read as gravy boats, hard header edge + dark boxes over painting, Endpoint vs Grade Gain hue close. FIX-1.md = Codex run 2 (log warm/codex-run-2.log). Next: re-render as r2-*, refuter check-2, send owner r2 beside ../render/r2-laptop-view.png. If run 2 fails the lamps again -> Claude builder (ROUTE-OK), never a 3rd Codex try.
- 2026-12-20 Warm r2 (Codex run 2): check-2 PASS WITH FIXES (warm/render/check-2.md), lamp polish only: finished halo scribbly -> two clean rings; new lamp nozzle teapot-ish -> upturned wick lip; started flame +25%. Sent owner r2-laptop-view, r2-laptop-part2, r2-ipad-port-view + old r2 for comparison. AWAITING his verdict; lamp polish folds into the next round with whatever he says.
- 2026-12-21 OWNER: warm subject page "fine" (approved) + "fix the lamps and start the question page". One Codex astra run does both: brief screens/question/BRIEF.md (Part A = 3 lamp SVGs in subject/warm/svg; Part B = question page, CALM, warm tokens, no painting; 8 pages laptop/iPad x unanswered/answered/exam/light). Sample = real peds question pedhd-inf-8 copied to screens/question/ref/ (+ quiz.js copy, figure). Log screens/question/codex-run-1.log. NEXT: re-render warm r3-laptop-part2 (lamps) + 8 question pages (page.ps1), refuter, send owner.
- 2026-12-21 Question r1 + lamps r3 (Codex run 1, screens/question/codex-run-1.log): both checkers pass. Renders screens/question/render/{laptop-*,ipad-*} + subject/warm/render/r3-*. check-1 PASS WITH FIXES (question/render/check-1.md): "Skip" wraps in laptop action card; "Your answer / Correct answer" markers wrap; raw chapter id "infection-rash" (needs display name, twice); verdict line + Explain lack icons; figure small (216 px); lamps: halo rings float detached from flame, new lamp still slightly teapot. Sent owner 5 pictures. AWAITING his verdict; fixes queue as question FIX-1 (Codex run 2). Lamps = 3rd round on that item: next lamp attempt goes to a Claude builder (ROUTE-OK), not Codex.
- 2026-12-21 OWNER: "change the color palette" -> picked "Marble and Egyptian blue" for the QUESTION page only (subject page stays warm brown). Question FIX-1.md = new tokens-marble.css + check-1 fixes 1-5, Codex run 2 (log question/codex-run-2.log). Brief carried a WRONG chapter name "Rashes and fever" (from memory); real = "Maculopapular exanthems" (modules.js:402) -> swap it in build_question.py + pages after run 2. Lamps (3rd try) -> Claude builder, ROUTE-OK. NEXT: render r2-* (page.ps1), refuter check-2, send owner; then /prep (step budget long past).
- 2026-12-21 Question r2 (marble, Codex run 2) + lamps r4 (Claude lean-drafter; generator scratchpad lamps/gen.py, may be wiped): check-2 PASS WITH FIXES / lamps PASS weak (question/render/check-2.md). Chapter name swapped to "Maculopapular exanthems" by main chat; check_question.py passes. Queued fixes: blue #3A6EA5 reads muted steel, not strong Egyptian blue, too little of it (no selected-option edge); right/wrong only as small text, add tinted option edge/fill; verdict icon thin/grey; dark bg near-black not stone, lighten; lamps at 36 px: flame speck, rings smudge -> enlarge/thicken; render light answered state. Sent owner r2 laptop x3 + iPad port + lamps strip. OWNER APPROVED AS IS 2026-12-21 ("No they are fine proceed to the next step") -- queued fixes DROPPED, not owed.
- 2026-12-21 committed b043418b (local; push not run here). APPROVED SO FAR: home (icons-c-flat r4), system board (system/), subject page WARM (screens/subject/warm, painted strip allowed on subject pages), question page MARBLE + Egyptian blue (screens/question, tokens-marble.css). NEXT = S4 batch 2: mock exam paper + results + review list (from app/js/quiz.js vResults 595, examFinish 665, examReview 705, vReview 1126, vWeak 1076 -- copy quiz.js into the new screen's ref/, never let Codex open app/). Decide per screen: answer-family screens (mock, review) = marble tokens; browse lists = warm. Same loop: brief -> Codex astra background -> page.ps1 renders -> Sonnet refuter -> SendUserFile -> owner. Then theory reader, then gate/profile/settings/overlays, then Figma upload (owner runs line), then S5 build plan.
- 2027-01-01 S4 batch 2 STARTED: screens/exam/BRIEF.md (14 pages: mock setup x2, topics sheet, hand-in, score x2, session result x3 = MARBLE; review deck x3, weakest chapters x2 = WARM, no strip). Real names/stems/pools in screens/exam/ref/sample-data.json (extractor: loads app/data in node vm, Q_ALL not QUESTIONS -- QUESTIONS is empty until a term is picked) + ref/quiz.js copy. page.ps1 now lives at progress/redesign-2026-12/page.ps1 (scratchpads get wiped). Codex astra run 1 log screens/exam/codex-run-1.log. NEXT: render 14 pages with page.ps1 (laptop 1440x900, iPad port 820x1180), Sonnet refuter check-1, send owner.
- 2027-01-01 Exam run 1 STOPPED clean (no files): sample-data lacked topic groups for the mockAdjust sheet -- my gap, fixed (groups.<module> added, brief says use specimen + mark it instead of stopping). Run 2 log screens/exam/codex-run-2.log. Counting run 1 as dispatch 1: if run 2 fails -> Claude builder (ROUTE-OK), no 3rd Codex try.
- 2027-01-01 Exam r1 (Codex run 2) 14 pages, check_exam passes; drill 19->24 fixed by main chat. check-1 PASS WITH FIXES (screens/exam/render/check-1.md): raw **bold** in ENT deck stems; backdrop '13 unanswered' vs dialog 3; double spaces in neuro summary; weak score bands need word/icon; module icons+colours missing; due/not-due tags identical; NOTES stale. Sent owner 5 pictures. FIX-1 queued until his verdict; next Codex slot (one job at a time).
- 2027-01-01 Owner: finish ASAP. Parallel: THEORY reader built by Claude lean-drafter (ROUTE-OK, Codex busy) in screens/theory/ (7 pages, check passes, render.py because page.ps1 hit script policy under that agent); refuter check-1 running. LAST BATCH screens/shell/BRIEF.md (gate, profiles, term picker, flagged, session, schedule, moved, empty term, case, jump, report, saved mock, toast; 20 pages) = Codex astra run 1, log screens/shell/codex-run-1.log. Figma reads work again 2027-01-01 (get_metadata ok); writes not probed; asked owner: test one upload now or upload all at end.
- 2027-01-01 Theory r1 check-1 PASS WITH FIXES (screens/theory/render/check-1.md): iPad-port wide table cuts 'The give-away' column, no scroll cue; book turns comparison table into record list; book-ipad-land p.3 blank foot; book top buttons cramped; 'specimen' chips clutter home/list; iPad hairline gold vs grey; intro 75-85 chars/line; no light book render. Sent owner 4 pictures. Theory FIX-1 -> same lean-drafter pattern (not Codex: Codex on shell batch).
- 2027-01-01 RULING (main chat, from the approved home): subjects are told apart by ICON, not colour -- home ship icons all share one palette; no module hues in tokens. Exam fix 5 closed as icons-only. Exam r2 (Claude lean-drafter, 8/9 + this) renders render/r2-*; refuter check-2 running. Theory FIX-1 builder running. Shell batch Codex running.
- 2027-01-01 Exam r2 check-2 PASS WITH FIXES; main chat then fixed: warm row border --line-control (matches approved cards), ellipsis only on real cuts (check_exam.py updated, passes). Left: ENT + neuro sail icons read as blobs at 20 px (minor). Sent owner r2 x4. AWAITING verdict.
- 2027-01-01 Theory r2 (lean-drafter FIX-1, 9/9, check passes); main chat restored gold header hairline (matches question page; FIX-1 item 6 was a wrong premise). Re-render via theory/render.py. Shell r1 (Codex run 1): 20 pages, check_shell PASS, rendered render/*; refuter check-1 running. After that: theory r2 + shell r1 pictures to owner, fixes, then Figma upload + commit.
- 2027-01-01 Theory r2 check-2 PASS WITH FIXES (all 9 confirmed). Left for build stage, not redesign (the live book paginates at run time in bkMeasure): iPad book p.3 40% blank, running head cut / names next section, 'table continues' side flips. Sent owner r2 x4.
- 2027-01-01 Shell r1 check-1 PASS WITH FIXES (entrance belongs with home). Sent owner 4 (sign-in, profiles, term picker, report). FIX-1 = Codex run 2 (log shell/codex-run-2.log): inline-style colour keys dropped (jump, schedule, flagged), Delete not danger, 5 portraits missing (my gap: now all 8 in ref/av), iPad lighthouse cropped, ordinal, case layout, toast must not dim.
- 2027-01-01 Shell r2 (Codex run 2) check-2 PASS WITH FIXES (shell/render/check-2.md). Small leftovers, fold into one last polish or the build: moved numerals (font shorthand resets font-variant-numeric; put it on the number rule), moved row dot looks like a checkbox, eyebrow full-width tint band shell.css:121, schedule Today/Missed keys match no card marking, profile frames uneven (only selected has tile). Sent owner r2 x4.
- 2027-01-01 STATE: EVERY SCREEN DRAWN. Approved earlier: home, system, subject warm, question marble. Awaiting owner verdict: exam r2 (screens/exam), theory r2 (screens/theory), shell r2 (screens/shell). Subjects told apart by icon, not colour (ruling above). NEXT: owner verdicts -> one polish pass for leftovers (Codex, one job) -> Figma upload of all approved screens (reads work again 2027-01-01; upload_assets links expire in 10 min, owner runs the line) -> S5 build plan. Owner wants it ASAP (new semester content waits on it): keep running builders in parallel (Codex one job + Claude lean-drafters, ROUTE-OK).
- 2027-01-01 Owner: 'continue here' (same session). POLISH-1 (screens/POLISH-1.md: shell leftovers 1-5 + exam small ENT/neuro icons) = Codex run, log screens/polish-1-codex.log. Then render r3 of touched pages, refuter, send.
- 2027-01-01 OWNER REJECTED exam/theory/shell r2: 'not fine, try designing them on figma' -- all four faults: plain+empty, don't match approved pages, cluttered, colours/type off. POLISH-1 Codex run STOPPED mid-way (partial uncommitted edits in exam/ and shell/ build+css; r2 committed 44ef9b38 is the clean state). Figma: use_figma WORKS (Starter, writes seem exempt from the 20/month read cap; Starter = 3 pages max, createPage refused). Work area = section 'S4 redesign 2027-01' (28:2) on page 05 Compare (8:2); reference slots 28:4 home, 28:5 subject warm, 28:6 question marble; upload script D:/scratch 2026/figma-upload-refs.ps1 (owner runs; Claude's curl POST denied). NEXT: draw a pilot screen in Figma (session result) beside the references, fixing the four faults, show owner, then the rest.
- 2027-01-01 FIGMA PILOT: 'S4 · Session result · pilot 1' = frame 31:2 in section 28:2 (page 8:2), drawn by a Sonnet general-purpose agent with use_figma (12 calls). Two columns: laurel ring hero 14/18 + caption + Continue/Return home left; Wrong answers (4) numbered list on one panel right. GFS Didot / Literata / Inter, marble hexes. Main chat looked: good direction; nit = 'Subjects' tab shown active. Downloading Figma exports is DENIED (curl + Invoke-WebRequest); view via use_figma node.screenshot or owner opens Figma. AWAITING owner: is this direction right?
- 2027-01-01 OWNER APPROVED pilot direction ('yes, draw the rest in figma'). Section 28:2 resized to 12800x6900 for 4 more rows (y 2300 + k*1100, frames x 120 + i*1560). Then Figma answered 'reached the Figma MCP tool call limit on the Starter plan' on a WRITE call: writes are NOT exempt in practice. Pilot nav fix (mute 31:5 'Subjects', hide underline 31:6) NOT applied. Screens still to draw, laptop only: exam 6 (mock-setup, mock-topics, mock-handin, mock-score, review, weak) · theory 4 (home, list, doc, book) · shell 15 (case, empty-term, flagged, gate-signin, gate-profiles, jump, manage-profiles, mock-resume, moved, profile-edit, report, schedule, session, term-picker, toast); content from the r2 html pages. AWAITING owner: free student plan vs draw-in-browser-in-pilot-style.
- 2027-01-01 OWNER RULED: draw the other 25 screens OUTSIDE Figma in the pilot's style (pictures to him, into Figma at the end). OWNER OK'd downloading the 3 OFL fonts (GFS Didot, Literata, Inter) into system/fonts/ - Claude's curl denied, owner runs 'D:\scratch 2026\get-fonts.ps1'. PLAN: (1) one ROUTE-OK lean-drafter builds screens/s4b/ kit per screens/s4b/BRIEF-kit.md (kit.css + parts/laurel.svg + results-laptop.html = pilot recreated; spec measured off Figma nodes there); main chat renders with page.ps1 and checks it against the pilot; (2) then 3 parallel lean-drafters on the kit, laptop 1440x900 only: exam 6 / theory 4 / shell 15 (names in previous bullet), content copied from the r2 html pages, marble for answer family, .warm for browse lists; Sonnet refuter; pictures to owner. No Clepsydra drawing (placeholder slot only), avatars = placeholder circles. Uncommitted POLISH-1 leftovers in exam/ + shell/ (stopped Codex run) still undecided - r2 superseded, likely git restore.
- 2027-01-01 S4b DONE r2: all 26 screens in screens/s4b/ on kit.css (pilot style), lean-drafters, refuter check render/check-1.md (13 FAIL) fixed in FIX-1; renders render/<name>-r2-view.png + contact sheets render/sheet-r2-1..5.png sent to owner. Commits 948b9f3c, (S4b r1), 90f482d7. Notes: mock-setup keeps app behaviour (tapping a length starts, no Start button); case page stem = entep-case-1 from C_ENT (main chat pasted it); schedule 3 Jan row dropped (no real ophtho topic in sources); profile-edit uses screens/shell/ref/av portraits (builder broke the initials rule; owner to say). Fonts: owner has NOT yet run D:\scratch 2026\get-fonts.ps1, renders use Georgia/Arial. AWAITING owner verdict on r2 sheets. Next after yes: S5 build plan (kit into app), Figma upload at the end. POLISH-1 leftovers in screens/exam + screens/shell still uncommitted, superseded.
- 2027-01-01 OWNER: brown warm screens 'don't look like light mode' -> kit.css body.warm now = light parchment (tokens-warm light block, primary #355E79, light state colours). 9 warm pages re-rendered r3, sheet-light-1..2 sent. Commit below.
- 2027-01-01 OWNER: 'full light mode with a switch'. Done per screens/s4b/BRIEF-light.md: kit.css body.warm = brown dark again, parchment under :root[data-theme=light] body.warm; marble light from existing token files; theme.js + head script on all 26 pages, key wardround.theme, #light forces light; Light/Dark button left of Review due. check-light.js PASS (min body contrast 7.30:1). Renders *-dark4/-light4-view.png, sheets sheet-dark4-1..5 / sheet-light4-1..5 (light sent to owner). Note: two light palettes (cool marble white for answer screens, parchment for lists) - owner not yet asked.
- 2027-01-01 owner: "use the cool white everywhere" — light mode is now ONE palette: `kit.css` `:root[data-theme="light"] body.warm` restates the tokens-marble.css light values (parchment gone); dark brown list screens unchanged. check-light PASS (warm light 12.04 / 7.30). Renders `screens/s4b/render/*-light5-view.png`, sheets `sheet-light5-1..2`. Open: portraits or letters on profile-edit; owner to run `get-fonts.ps1`; then S5 build plan.
- 2027-01-01 owner: profile avatar = the picture if one is set, else the initial letter. Shown on gate-profiles + manage-profiles (Nour has a portrait, Omar/Salma letters); `shell-a.css` `img.avatar`. Fonts now downloaded into `system/fonts/` (owner ran get-fonts.ps1); renders from here use the real faces. Sheet `screens/s4b/render/sheet-profiles6.png`. NEXT: fresh chat, S5 build plan (new look into `app\`).
