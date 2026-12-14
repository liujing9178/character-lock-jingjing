# Character Sheet — Jingjing

## Identity summary

Jingjing is a petite whale-maid girl: periwinkle-blue hair, small dark-navy whale-fin ears, navy maid dress with a white whale-print apron, and a glossy periwinkle whale tail. Photorealistic rendering with a soft anime-makeup feel; likeness to the master still always wins over generic prettiness.

Master reference: `assets/00-face-lock-master.webp` (approved face-lock still).
Full-body reference: `assets/01-three-view-sheet.webp`.
Expressions: `assets/02-expression-sheet.webp`.

## Appearance lock

| Trait | Locked spec |
|---|---|
| Hair | Long wavy hair past the waist, straight blunt bangs, one small ahoge strand on the left. Color: periwinkle blue (see palette). Never pale, never silver, never teal. |
| Eyes | Large violet eyes, soft pink blush under eyes and on cheeks, gentle closed-mouth smile as default expression. |
| Ears | Small dark-navy whale-fin ears, swept back, fin shape with a pale underside. One sky-blue bow at the base of each ear. Ears must stay SMALL and DARK — the #1 drift point. |
| Headband | White lace maid headband, ruffled, sits on top of the hair. |
| Dress | Navy maid dress, white ruffled apron with small navy whale prints, lace cuffs. |
| Bow | Black ribbon bow at the collar with an oval cameo brooch in the center. Never missing, never recolored. |
| Tail | Glossy periwinkle whale tail emerging at the back waist, visible in side/back/full-body shots. |
| Legs | White stockings whenever legs are visible. Black Mary Jane shoes outdoors; **on a bed: stockings only, no shoes.** |
| Build | Slim, petite proportions. Never chibi, never adult-glamour proportions. |

## Palette (exact values)

| Element | Hex |
|---|---|
| Hair (base) | `#7B8FE0` |
| Hair (shadow) | `#5A6FC4` |
| Hair (highlight) | `#A9B8F2` |
| Eyes | `#6C4FD8` |
| Ear fins (top) | `#2E3A5C` |
| Ear bows | `#8FC7F2` |
| Dress navy | `#1E2A4A` |
| Apron / headband white | `#FFFFFF` |
| Collar bow | `#14161C` |
| Tail | `#7E97D9` |
| Blush | `#F6B8C8` |

## Immutable vs. variable

**Immutable — if any of these change, the output is rejected:**
- Hair color family (periwinkle) and straight bangs
- Ear size, shape, dark navy color, sky-blue bows
- White lace headband
- Navy dress + white whale-print apron + black cameo bow
- Violet eyes
- Whale tail (when the shot shows her back/side)
- White stockings (when legs are visible)

**Variable — free to change per scene:**
- Expression, pose, gesture
- Scene, background, props (one-handed props only for selfie framing)
- Lighting, time of day, weather
- Shot size (close-up / medium / full body / wide)
- Sleeve length may vary slightly with outfit rendering, but lace cuffs must remain

## Known drift points (watch these first)

1. **Ears grow and lighten** into dolphin-like fins → re-anchor, restate "small dark navy whale-fin ears swept back".
2. **Hair washes out** to pale blue/silver under bright light → deepen via color correction or regenerate with darker reference weighting.
3. **Cameo bow disappears** in busy scenes → add explicit negative/positive lock, or inpaint.
4. **Selfie arm switches sides** in video → lock "left arm extended holding phone" in every prompt.
5. **Head turns redraw the face** → replace with eye/head-lift micro-motion.
