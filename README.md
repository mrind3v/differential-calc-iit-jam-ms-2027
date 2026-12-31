# IIT JAM MS 2027 — Differential Calculus Interactive Trainer

An interactive, multi-unit-ready practice & timed CBT mock web app built around the **93-question Differential Calculus problem set** (`38 MCQ · 23 MSQ · 32 NAT`, original `Q1–Q108` numbering preserved with 15 rare non-PYQ items removed) synthesized from the official JAM 2027 Mathematical Statistics syllabus, Short Notes v2 (Points 1–61), and 2005–2025 PYQs.

- **Live App:** https://mrind3v.github.io/differential-calc-iit-jam-ms-2027/
- **Repository:** https://github.com/mrind3v/differential-calc-iit-jam-ms-2027

## Features

- **Offline-bundled KaTeX rendering** across all 93 problem statements, options, multiline solutions, `"Spot It Fast"` cues, and trap notes (6,216 expressions verified with 0 parse errors).
- **All three JAM MS formats:**
  - **MCQ** (single-select radios, toggleable JAM negative marking: `-1/3` on 1M, `-2/3` on 2M)
  - **MSQ** (multi-select checkboxes, exact-set grading, no negative marking)
  - **NAT** (numeric input with exact or JAM-style rounding tolerance + built-in scientific **Virtual Calculator**)
- **Smart Filters & Palette:** Filter by Pattern (`DC-01`–`DC-26`, 25 active), Format, Difficulty (`Core`, `Exam-Standard`, `Trap-Heavy`), Status (`Unattempted`, `Correct`, `Incorrect`, `Flagged`), `[Hybrid/Twist]`, `★ Under-represented Syllabus Gaps`, or keyword search.
- **Timed CBT Mock Simulator:** Featured **Full Problem Set Test (93 Q · 205 min default, configurable pace & JAM CBT vs sequential order)** covering the entire bank, plus Mini Drill (15Q/30m), Unit Mock (30Q/60m), Trap-Heavy Gauntlet (20Q/45m), Syllabus Gaps Mock (20Q/40m), Weak-Pattern Queue (up to 15Q/30m), and Full Marathon (60Q/120m).
- **Keyboard Shortcuts (`?` modal):** Fast hands-on-keyboard navigation and answering — `N`/`→` (next), `P`/`←` (prev), `A`–`D` or `1`–`4` (select MCQ / toggle MSQ), `Enter` (submit in Practice), `S` (toggle Solution Drawer), `F` (flag), `X` (clear), `V` (Virtual Calc on NAT), `Esc` (close dialog). Automatically paused while typing in text/NAT inputs.
- **3-Tier Solution & Revision Drawer (`<dialog>`):** Official answer/tolerance, readable multiline **Fast Exam-Hall Solution**, expandable **Standard Step-by-Step Solution**, brief **Other In-Syllabus Approaches**, multiline **Common Mistake** & **Pattern Traps**, `"Spot It Fast"` cue, mapped PYQs, and quick-add to the Mistake Log.
- **Pattern Audit Tab:** All 25 active archetypes (`DC-01`–`DC-26`, excluding empty `DC-22`) with expanded multiline exam-hall triggers, Short Notes v2 shortcuts, trap checklists, syllabus-gap filters (`★ Syllabus Gaps (6)`), keyword search, live accuracy pills, and one-click practice links.
- **Analytics & Weak-Pattern Queue:** Overall JAM marks, format breakdown, sortable responsive pattern-accuracy table, and one-click Weak-Pattern Drill.
- **Persistent Mistake Log:** Auto-logs missed attempts in `localStorage` with KaTeX/Markdown-rendered notes, supports category tags, notes, resolve toggles, **CSV & JSON export**, and **JSON import**.
- **Light / Dark / System Theme:** Follows OS preference by default with FOUC-free manual override.

## Local Development

```bash
npm install
npm run dev
```

Verify KaTeX expressions and build for production:

```bash
npm run verify:katex
npm run build
npm run preview
```

Regenerate the Differential Calculus JSON from the parent Markdown file and re-apply enrichment (never alters mathematical content):

```bash
npm run parse:dc
```

To re-apply only the enrichment modules (`scripts/enrichment/`) without re-parsing the base Markdown:

```bash
npm run enrich:dc
```

## Adding a New Unit (Multi-Unit Schema)

No React components need to change:

1. Create a JSON file matching the `UnitDataset` schema in `src/types/trainer.ts` (use `src/data/units/differential-calculus.json` as a template) and save it as `src/data/units/<your-unit>.json` (e.g., `linear-algebra.json`).
2. Import and append it to `UNITS` in `src/data/units/index.ts`.
3. Run `npm run verify:katex && npm run build`. The unit selector dropdown automatically appears in the header bar once `UNITS.length > 1`.
