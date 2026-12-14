[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/liujing9178/character-lock-jingjing/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/liujing9178/character-lock-jingjing/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the [Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976) bounty on make.fun.

# Lock the Character, Lock the Look — Jingjing Identity Lock System

A reproducible character-consistency system for AI image/video generation, built around one original character: **Jingjing**, a whale-maid girl. The system keeps her face, hair, ears, outfit, colors and tail stable across scenes, poses, expressions, shot sizes and lighting.

![Face-lock master](assets/00-face-lock-master.webp)

## The problem

Text prompts alone cannot hold visual identity. Ask a model for "the same blue-haired maid girl" ten times and you get ten cousins: hair lightens, ears grow, bows vanish, dress color drifts. This repo solves it with a **reference-anchored lock**: one approved master still + a written identity spec + fixed prompt blocks + a QA checklist that rejects drift before it ships.

## What's inside

| File | What it does |
|---|---|
| [character-sheet.md](character-sheet.md) | The identity spec: appearance, exact palette, outfit, immutable vs. variable traits |
| [prompts.md](prompts.md) | Copy-paste prompt blocks: identity lock, negative lock, scene templates |
| [workflow.md](workflow.md) | Step-by-step reproducible generation workflow (reference → generate → QA → fix) |
| [pitfalls.md](pitfalls.md) | Drift catalogue: what breaks, why, and the fix for each |
| [tests/README.md](tests/README.md) | Consistency test protocol and results |
| [transcript.md](transcript.md) | Clean production log of how this entry was made |

## Reference assets

- `assets/00-face-lock-master.webp` — the approved face-lock master still. **Every generation starts from this image.**
- `assets/01-three-view-sheet.webp` — front / side / back full-body reference.
- `assets/02-expression-sheet.webp` — six-expression reference (smile, excited, shy, surprised, sleepy, pouting).
- `assets/03-consistency-tests.webp` — cross-scene test grid: sunny park, warm café night, rainy close-up, seaside sunset wide shot.
- `assets/04-failure-and-fix.webp` — a real drift failure (washed-out hair, oversized pale ears, missing bow) next to the corrected, re-anchored result.

![Three-view sheet](assets/01-three-view-sheet.webp)
![Expression sheet](assets/02-expression-sheet.webp)
![Consistency tests](assets/03-consistency-tests.webp)

## Core idea in 30 seconds

1. **Lock a master still first.** Iterate on one image until likeness is approved. Never generate scenes from text alone.
2. **Write the identity down.** Exact colors, immutable traits, and known drift points go in `character-sheet.md`, not in your memory.
3. **Anchor every generation** to the master still (image reference / character reference / img2img), with the fixed identity prompt block from `prompts.md`.
4. **Cut motions that force redraws.** Head turns, hand swaps and two-handed props are where ears, bows and faces mutate. Design shots around the lock, not against it.
5. **QA every output** against the checklist in `workflow.md`. Drifted outputs are rejected or re-anchored, never published "close enough".

## License / originality

Jingjing is an original character design created for this project. All images in `assets/` were generated for this entry from the author's own locked master still.
