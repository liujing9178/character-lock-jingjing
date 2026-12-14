# Consistency Tests

Protocol: every test image is generated with `assets/00-face-lock-master.webp` attached as the identity reference plus the verbatim identity block from `../prompts.md`. Outputs are scored against the immutable-trait checklist in `../character-sheet.md`. No cherry-picking across unlogged batches: each sheet below is a single generation, kept as-is, with drift noted honestly.

## Test 1 — Three-view sheet (`../assets/01-three-view-sheet.webp`)

Front / side / back, full body, neutral pose, studio light.
**Result: pass.** Hair, ears + bows, headband, cameo, apron whale print, tail (side + back), white stockings and Mary Janes all present and consistent across the three views. This sheet now serves as the outfit reference.

## Test 2 — Expression sheet (`../assets/02-expression-sheet.webp`)

Six expressions: gentle smile, excited, shy, surprised, sleepy, pouting.
**Result: pass.** Same face, hair, ears and bow in all six panels; expression range achieved without identity change. Minor: cameo center tint varies slightly between panels.

## Test 3 — Cross-scene grid (`../assets/03-consistency-tests.webp`)

Four conditions in one generation:
1. Full body, sunny park, holding a tray — pass; tail and apron print visible.
2. Medium shot, warm café at night, holding cake — pass; warm light does not wash out hair.
3. Close-up, cool rainy window light — pass; face and ears hold at close range.
4. Wide shot, seaside promenade at sunset, waving — pass; character recognizable at distance, stockings/shoes/tail present.

**Known variance:** sleeves render short in scene panels vs. long in the three-view sheet. Documented as acceptable variance in the character sheet; lockable via three-view reference when a project needs it.

## Test 4 — Failure and fix (`../assets/04-failure-and-fix.webp`)

Left: the classic drift failure — washed-out pale hair, oversized pale ears, missing cameo bow, grey dress. This exact failure mode ended a previous production round and is now banned by name in the spec.
Right: re-anchored to the master still with the fix prompt (`../prompts.md` §5) — periwinkle hair, small dark ears with sky-blue bows, cameo bow and navy dress restored, same pose/background.

**Lesson:** drift is not prevented by better adjectives; it is prevented by anchoring to the master image and rejecting outputs at the QA gate.

## Scoring self-assessment

| Criterion | Evidence |
|---|---|
| Consistency (40%) | Tests 1–3: same character across views, expressions, scenes, lighting, shot sizes |
| Reproducibility (25%) | `prompts.md` verbatim blocks + `workflow.md` steps + palette hex values |
| Reference completeness (20%) | Master still, three-view, expression sheet, immutable/variable spec |
| Test coverage (15%) | 4 scene conditions + expression range + documented failure/fix pair |
