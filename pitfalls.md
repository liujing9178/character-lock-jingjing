# Pitfalls — Drift Catalogue

Every entry below was observed in real production with this character. Format: symptom → cause → fix.

## 1. Ears grow and turn pale
- **Symptom:** small dark whale fins become large light dolphin-like ears.
- **Cause:** the model has stronger priors for big cute ears than for this design; any head motion forces an ear redraw, and each redraw drifts bigger/lighter.
- **Fix:** restate "small dark navy whale-fin ears swept back" in every prompt; cut head turns; re-anchor from the master still. Never accept a "cute" bigger ear — it compounds.

## 2. Hair washes out
- **Symptom:** periwinkle `#7B8FE0` fades to pale blue or silver, especially in bright/backlit scenes.
- **Cause:** lighting prompts overpower hair color; video models flicker hair color frame to frame.
- **Fix:** deepen in post toward the palette value; prefer front/side lighting; in video, shorter clips and segment re-anchoring.

## 3. Accessories vanish
- **Symptom:** cameo bow or ear bows disappear in busy scenes.
- **Cause:** small high-contrast details are the first thing dropped under scene complexity.
- **Fix:** name them in the identity block every time; inpaint if the rest of the frame is perfect; otherwise regenerate.

## 4. Face becomes a cousin
- **Symptom:** recognizably "a blue-haired maid" but not Jingjing.
- **Cause:** generating from text, or from a drifted intermediate image instead of the master.
- **Fix:** always anchor to `00-face-lock-master.webp`, never to yesterday's output. Face drift = discard, not repair.

## 5. Selfie logic breaks
- **Symptom:** phone arm switches sides mid-clip; two hands hold props while supposedly filming.
- **Cause:** the model doesn't track which hand holds the camera.
- **Fix:** lock "left arm extended holding phone" verbatim; one-handed props only; the other person in the story never appears on screen.

## 6. Motion forces redraws
- **Symptom:** turning the head, spinning, or large gestures mutate ears/face/bow.
- **Cause:** occluded features must be hallucinated back.
- **Fix:** design micro-motions (blink, smile, head lift, eye brightening). If the story needs a turn, cut to a new anchored shot instead.

## 7. Sleeve/outfit micro-drift
- **Symptom:** sleeve length, apron print density, cuff shape vary between shots (visible in our own test grid: short sleeves in scenes vs. long in the three-view).
- **Cause:** outfit details are lower priority than face/hair for the model.
- **Fix:** decide per project whether it's acceptable variance (documented in the character sheet) or lock it with the three-view in the reference set.

## 8. Background looks fake
- **Symptom:** character is locked but the room looks AI-generated, breaking believability.
- **Cause:** scene prompts describe "a cozy room" instead of a real place.
- **Fix:** describe specific lived-in details, real light sources, slight mess; judge background realism at the same QA gate as identity.

## 9. The rejected variant returns
- **Symptom:** an explicitly rejected design (pale hair + big light ears) reappears weeks later.
- **Cause:** it lives in old files/prompts and gets reused as reference.
- **Fix:** ban it by name in the spec; keep exactly one master file; delete or quarantine rejected variants.
