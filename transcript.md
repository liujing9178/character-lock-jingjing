# Production Transcript (clean log)

Task: make.fun bounty "Lock the Character, Lock the Look" — build a reproducible character identity-lock system around one original character and deliver it as a public GitHub repo.

## Log

1. **Brief analysis.** Requirements extracted: identity spec with exact palette and immutable/variable traits; reference sheets (three-view, expressions); reproducible prompt/workflow; cross-scene consistency tests including a failure case; pitfalls; clear README. Scoring weights noted: consistency 40%, reproducibility 25%, reference completeness 20%, test evidence 15%.

2. **Character selection.** Chose the author's original character Jingjing, whose design was already locked in prior production: periwinkle hair, white lace headband, small dark-navy whale-fin ears with sky-blue bows, navy maid dress, white whale-print apron, black cameo bow, lace cuffs, periwinkle whale tail, white stockings, black Mary Janes. A previously rejected variant (pale hair, oversized light ears) was explicitly banned and later used as the documented failure case.

3. **Master still.** Reused the owner-approved face-lock still as `assets/00-face-lock-master.webp`. This file is the anchor for every generation below; no scene was generated from text alone.

4. **Reference generation.** With the master still attached as identity reference and a fixed identity prompt block, generated in single calls:
   - `01-three-view-sheet.webp` — front/side/back full body.
   - `02-expression-sheet.webp` — six-expression grid.
   - `03-consistency-tests.webp` — 2x2 cross-scene grid (park / café night / rainy close-up / seaside sunset).
   - `04-failure-and-fix.webp` — drifted failure vs. re-anchored correction, same pose.

5. **QA.** Each image was visually inspected against the immutable-trait checklist (hair color/bangs, ear size/color/bows, headband, cameo, dress/apron, eyes, tail, stockings). All four passed; minor variance logged honestly (cameo tint variation; short vs. long sleeves in scene panels).

6. **Documentation.** Wrote README, character sheet (with exact hex palette), prompt blocks with parameters, step-by-step workflow, drift pitfalls catalogue from real production experience, and the test protocol/results.

7. **Status at log time.** Repository assembled locally. Not yet published; publication and bounty submission pending owner confirmation, including a final entry-fee check on the bounty page before submitting.
