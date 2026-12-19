# Brief: draw concept boards in Figma (Alexandria redesign, stage S2)

ROUTE-OK: no fleet seat can drive Figma; only Claude has the Figma connector.

## Goal
Draw concept boards in an existing Figma file so the owner (a medical student, no design background)
can pick a direction for his study app "Herophilus". Each board = three laptop screens, 1440x900:
1. Home: four subjects — ENT (2,240 questions), Ophthalmology (1,853), Neuropsychiatry (1,047),
   Pediatrics (1,897) — with progress, a "continue where you left off" entry, and a review-due count.
2. Subject page (ENT): chapter list with progress per chapter (e.g. Otalgia, Otitis media, Hearing
   loss, Epistaxis, Tonsils, Larynx), buttons Practise all / Unanswered / Mock exam.
3. Question screen, answered state, using THIS real question (id `enthd-ear-18`, chapter Otalgia):
   Stem: "An 8-year-old boy has ear discharge and pain. The otologist finds that the child screams
   in pain whenever the tragus is touched. Which of the following is the most probable diagnosis?"
   (bold the phrase "screams in pain whenever the tragus is touched").
   Options: A Acute otitis media · B Chronic otitis media · C Acute otitis externa (correct, chosen)
   · D All of the above. Show it answered correctly, with the explanation below:
   "Tragal tenderness — pain on pressing the tragus or pulling the pinna — localises disease to the
   external canal, because those manoeuvres move the cartilaginous canal itself. With discharge and
   pain, this is acute otitis externa." Plus a bank chip "House", a timer, next/previous, flag.
Also put a small text note frame beside the three screens: concept name, one-paragraph idea, what the
reward loop is. Plain English.

## Your concepts (you draw only these; another worker draws the others on other pages)
{{CONCEPTS}}

## Read first
- `D:\claude os\Medical school\Herophilus\progress\redesign-2026-12\research-spec.md` — the research.
  Use its palette (section 3, dark palette for these boards), type pairing (section 2), motif
  rules (section 1), concept notes (section 5). Grep for the section you need; do not re-read.
- `D:\claude os\Medical school\Herophilus\style\*.md` if present (drafts; spec wins on conflict).
- Figma skills, via the `get_figma_skill` tool, BEFORE any `use_figma` call:
  `skill://figma/figma-use/SKILL.md` and `skill://figma/figma-generate-design/SKILL.md`.
  Pass `skillNames: "resource:figma-use,resource:figma-generate-design"` on every mutating call.

## Figma
- fileKey `GgU2DVDESDhPoZs2dhpBt1`, sessionId `f452e660-b24c-4568-b87e-01bf221646ef` on every call.
- Create ONE new page per concept named exactly as given above. Switch page once per call. Never
  touch other pages (another worker is drawing in parallel; the "00 Pilot" page stays).
- Check fonts with `figma.listAvailableFontsAsync()` before using them; if a spec font is missing,
  use the closest available and say which in the note frame.
- Use auto-layout. Build motifs (key pattern, wave rule, tiles, lighthouse beam, chalk lines) from
  vectors / `createNodeFromSvg`. No photos, no generated images in this round.

## Hard rules
- The app has a mascot, the Clepsydra (a water-clock figure, the owner's own artwork). NEVER draw
  her or anything resembling her. Where the session timer sits, put a plain rounded placeholder
  labelled "Clepsydra — owner's art goes here".
- No emoji. No chirpy copy ("Great job!"). One corner-radius scale per board. No purple gradients,
  no glowing neon, no lens flares. It must not look AI-made.
- Body text at least 16 px on the question screen; text contrast must meet 4.5:1 (spec palette already
  passes; do not invent new text colours).
- Show correct vs wrong with an icon or shape too, not colour alone.

## Budget and reporting
- Stop by ~60 tool calls, even if unfinished; a partial board reported honestly is fine.
- One screenshot per screen after composing it (`node.screenshot()` or `get_screenshot`), fix what is
  clipped or overlapping, then stop.
- Append progress as you go to `D:\scratch 2026\redesign-2026-12\boards-{{WORKER}}.md` (page id,
  frame ids, done/not done, fonts used), so a crash loses nothing.
- Return to the orchestrator ONLY: page ids, frame ids, what is unfinished, any rule you could not
  meet. No screenshots in the reply.
