# Workflow — Reproducible Identity Lock

## Principle

**Likeness is locked in a still, then defended in every generation.** A text description is a supporting document; the approved master image is the anchor. Every step below exists to stop the model from quietly redesigning the character.

## Step 1 — Lock the master still

1. Generate candidate portraits from the identity block (`prompts.md` §1).
2. Iterate on ONE candidate: fix hair depth, ear size/color, bow, headband — one variable per iteration, always editing the version the owner just approved, never regenerating from scratch.
3. Owner approves likeness. That file becomes `assets/00-face-lock-master.webp` and is frozen. Any later "improvement" creates a new version, never overwrites the master silently.

> Lesson baked into this system: a rejected variant (pale hair, oversized light ears) must be explicitly banned by name in the spec, or it will keep coming back. See `assets/04-failure-and-fix.webp`.

## Step 2 — Build the reference pack

From the master still, generate and approve:
- Three-view sheet (front/side/back, full body) → outfit, tail, stockings, shoes.
- Expression sheet (6 expressions) → face behavior range.
- Detail crops if needed (ear + bow, cameo, apron print).

Reference set for scene generation = master still + three-view + previous shot's tail frame (for sequences).

## Step 3 — Generate scenes, anchored

1. Attach the master still as image/character reference on **every** call.
2. Prompt = identity block (verbatim) + scene block (only what changes).
3. One action per shot. For video: lock the still first, then animate minimally.
4. Batch 4, select 1. Log prompt + seed + reference files with the kept output.

## Step 4 — QA gate (reject, don't rationalize)

Check every output against `character-sheet.md` immutable list:
- [ ] Hair periwinkle, bangs straight
- [ ] Ears small, dark navy, swept back, sky-blue bows present
- [ ] Headband present, cameo bow present
- [ ] Dress navy, apron white with whale print, lace cuffs
- [ ] Violet eyes, face matches master
- [ ] Tail present in side/back/full-body shots
- [ ] White stockings if legs visible; no shoes on bed
- [ ] No extra limbs, hands sane

Any unchecked box = reject or re-anchor (Step 5). "Close enough" is how drift compounds across a series.

## Step 5 — Fix drift

| Drift | Fix |
|---|---|
| Hair washed out | Color-correct toward `#7B8FE0`, or regenerate with stronger reference weight |
| Ears grew/lightened | Re-anchor edit with §5 prompt in `prompts.md`; text-only fixes rarely hold |
| Bow/headband missing | Inpaint the accessory, or regenerate — do not ship without it |
| Face changed | Discard. Face drift is not fixable in post; regenerate from master |
| Arm/hand swapped (video) | Re-prompt with explicit side lock; cut the motion if it persists |

## Step 6 — Sequence continuity (multi-shot / video)

- Chain shots: previous shot's tail frame joins the reference set for the next shot.
- Keep camera logic honest: selfie = one arm extended, arm's-length distance, amateur movement, fast zooms only.
- Replace redraw-forcing motions (head turn toward a door) with micro-motions (eyes brighten, head lifts).
- Backgrounds must look real and lived-in; a fake background breaks identity believability as surely as a wrong face.

## Reproducing this entry

1. Take `assets/00-face-lock-master.webp` as reference.
2. Run the three templates in `prompts.md` §3 (three-view, expression, test grid).
3. QA with Step 4. You should land within normal stochastic variation of `assets/01–03`.
