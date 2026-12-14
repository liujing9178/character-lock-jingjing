# Prompt Blocks

Copy-paste blocks. The identity block never changes; only the scene block does. Always attach `assets/00-face-lock-master.webp` as the image/character reference — the text block supports the reference, it does not replace it.

## 1. Identity lock block (use verbatim in every generation)

```
the exact same girl as the reference image, identity locked: periwinkle blue
long wavy hair with straight blunt bangs, white lace maid headband, small
dark navy whale-fin ears swept back with sky-blue bows, large violet eyes,
soft pink blush, navy maid dress, white ruffled apron with small whale
print, black cameo bow at the collar, lace cuffs, glossy periwinkle whale
tail, white stockings, black Mary Jane shoes, slim petite build,
photorealistic, soft anime makeup feel
```

## 2. Negative lock block

```
pale hair, silver hair, teal hair, oversized ears, light-colored ears,
dolphin ears, cat ears, missing headband, missing bow, red dress,
black stockings, bare legs, chibi, different face, older woman,
extra limbs, deformed hands
```

## 3. Scene templates

**Three-view reference sheet**
```
Character reference three-view sheet of [identity block], full body, front
view, side view and back view standing in a row on a plain light gray
studio background, neutral standing pose, even studio lighting, no text.
```

**Expression sheet**
```
Expression reference sheet, 2x3 grid of head-and-shoulders portraits of
[identity block]: gentle smile, bright excited smile, shy blush looking
down, surprised, sleepy, pouting. Plain light background, no text.
```

**Cross-scene consistency test**
```
Consistency test grid, 2x2 panels of [identity block] in four conditions:
(1) full body in a sunny park holding a tray, (2) medium shot in a warm
cafe at night holding a cake, (3) close-up face in cool rainy window
light, (4) wide shot on a seaside promenade at sunset waving. No text.
```

**Selfie video still (face-lock first, animate second)**
```
Arm's-length selfie of [identity block], left arm extended holding the
phone, amateur handheld framing, real lived-in background, [one simple
action], no head turn, eyes brighten and head lifts slightly.
```

## 4. Parameters that worked

| Setting | Value | Why |
|---|---|---|
| Reference image | `00-face-lock-master.webp` on every call | Text alone cannot hold ears/hair/bow |
| Reference strength | High (character-reference / fidelity mode where available) | Likeness > scene freedom |
| Aspect | 1:1 for sheets, 16:9 for scene tests | Matches delivery format |
| Seed | Fixed per series when the tool exposes it; log it with the output | Reproducibility |
| Batch | Generate 4, keep 1 | Drift is stochastic; selection is part of the system |
| Motion (video) | Minimal: blink, smile, slight head lift | Large motion forces feature redraws |

## 5. Re-anchoring prompt (when an output drifts)

```
Keep the composition, pose and background of this image unchanged. Restore
the character to the reference: deepen hair to periwinkle blue #7B8FE0,
shrink ears to small dark navy whale fins swept back with sky-blue bows,
restore the black cameo bow and navy dress. Do not change the face shape.
```
