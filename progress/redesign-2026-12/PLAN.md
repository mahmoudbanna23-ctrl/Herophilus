# Herophilus redesign from zero: ancient Alexandria, designed in Figma first

## Context
Owner 2026-12-06: start the UI/UX redesign from scratch, inspired by ancient Greek Alexandria, using
the Figma connector. Answers to the framing questions:
- Scope **"Everything"**: the `ui/next` work (stage 0-2 React shell, look C Lighthouse) is dropped as
  the base. It is NOT deleted: branch `ui/next` and worktree `..\Herophilus-ui` stay as they are
  until the owner says otherwise. Start point = today's live `app\` on `main`.
- Strength of the Alexandria feel: **"be creative, what else can we do?"**, so the owner picks after
  seeing concepts, not from a word list.
- Figma: **design there first**. Every screen is drawn in Figma, owner reviews there, then it gets built.
- Deadline: none fixed.
- Commander: Opus (running chat).

Standing rules that bind this work: the Clepsydra art is fixed and never redrawn; no AI-looking design
(no emoji, no chirpy copy, one radius scale); premium gaming feel; laptop + iPad first; motion is copied
open-licence code with source recorded; `wardround.*` keys and the engine logic are untouched.
Memory to correct on approval: "No Figma" (owner now designs with Figma, 2026-12-06).

Known risk: Figma account seat is **View** on the starter plan (whoami, 2026-12-06). Drawing may be
refused. Measured first, before anything else.

## Concepts to show the owner (the "what else can we do" answer)
Each is a full direction, drawn as one Figma board (home, subject page, question screen):
1. **The Physician's Notebook**: Herophilus's own anatomy school. Red-chalk and iron-gall ink
   sketches, margin notes, ruled papyrus. Calmest; ties straight to the app's name.
2. **The Scroll Hall**: the Library itself. Subjects are scroll cabinets, chapters are scrolls with
   hanging title tags (the Library's real labelling habit), finished chapters unroll. Search is the
   "Pinakes", Callimachus's catalogue.
3. **The Mosaic Floor**: every correct answer lays one tile; a finished chapter completes a mosaic
   panel; a subject completes a floor. Most game-like reward loop.
4. **The Pharos at Night**: harbour in the dark, the Lighthouse brightens as mastery grows; ships come
   in as reviews fall due.
Ideas that combine across concepts (mosaic rewards inside the Notebook, etc.) are offered with the boards.

## Stages
**S0 Figma pilot.** Main chat reads the Figma skill index, creates one test file, draws one frame.
Done when: a frame exists and reads back, or the refusal is recorded and the owner is asked one plain
question (upgrade seat, or switch Figma to mood-board role).

**S1 Research (researcher, Sonnet, one bounded job; gateway is down so its web search is Claude's).**
Facets: Alexandrian art and ornament (mosaics, Fayum portraits, Ptolemaic architecture, papyrus
layout); type with full Greek support, offline licence, readable for hours; best-in-class study apps
(AMBOSS, Anki, Duolingo rewards) for what to steal; colour from real materials (papyrus, marble,
bronze, Egyptian blue). Output `progress\redesign-2026-12\research-spec.md`, every line sourced or
marked unverified. Owner sees the facet list before the job runs.

**S2 Concept boards.** Paint/texture assets via `/generate` (free Codex image seat), seeded from a new
`style\` folder (six draft files). A Claude builder (`ROUTE-OK: no fleet seat can drive Figma`) draws
the 4 boards in Figma from the spec. Owner picks one or a blend, plus the strength (clean / painted
outside-calm inside / full world).

**S3 Design system in Figma.** Colours, type scale, spacing, radius, ornaments, buttons, cards,
progress pieces, motion notes, light + dark, laptop and iPad sizes. Owner approves.

**S4 Screens in Figma.** From the live app's real screen list (14 views, 31 overlays, 7 flows, as
counted in `ui/INVENTORY.md` on `ui/next`, re-checked against `app\` first). Batches: shell + home +
subject, then quiz/mock/review, then theory reader, then gate/profile/settings/overlays. Owner reviews
each batch in Figma comments.

**S5 Build plan.** Only after S4 is approved: choose how to build (reuse parts of `ui/next` or not;
owner's call then), write that plan separately.

## Files
- New: `progress\redesign-2026-12\` (PLAN, RESUME, research-spec, briefs), `style\` (six drafts).
- Updated: `progress\ui-next\RESUME.md` line under "Changed since" (owner's answer: dropped as base,
  kept on disk); project `MEMORY.md` redesign bullet; the "No Figma" memory file.
- Never touched: `app\`, `Semester 8\`, Clepsydra PNGs, `ui/next` branch.

## Acceptance (gate)
- Every Figma frame reads back via the Figma tools, and a screenshot is taken of it.
- A `refuter` (Sonnet) checks each board and batch against the spec and the standing rules
  (contrast AA measured, no emoji, Clepsydra untouched, iPad + laptop frames present).
- Owner's pick recorded verbatim at each stage before the next starts.

## Stopping conditions
Figma refuses writes: stop, ask the owner. Research cannot source a facet: mark it unverified, never
guess. Two failed dispatches on one job: Claude role, never a third try.

## Verification
S0: frame round-trips (create, then read back + screenshot). S2-S4: screenshots of every frame shared
with the owner; refuter report on disk; contrast numbers measured from the Figma colour values.
