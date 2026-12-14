#!/usr/bin/env python3
"""Character identity lock helper.

Prints the reusable identity-lock prompt block for Jingjing so any
image/video generation session can paste the same locked description.
See prompts.md / prompt-blocks.md for the full templates and workflow.md
for the six-step process.
"""

IDENTITY_LOCK = (
    "same original character Jingjing: periwinkle-blue long hair with straight "
    "bangs, white lace headband, small dark-navy whale-fin ears with sky-blue "
    "bows swept back, purple eyes, navy maid dress with white ruffled apron "
    "(small whale print), black cameo bow at the collar, lace cuffs, glossy "
    "periwinkle whale tail, white stockings, black Mary Jane shoes"
)

NEGATIVE_LOCK = (
    "different character, changed hairstyle, light-colored hair, big ears, "
    "dolphin ears, missing bows, missing tail, bare legs, different outfit"
)


def build_prompt(scene: str) -> str:
    return f"{IDENTITY_LOCK}, {scene}. Avoid: {NEGATIVE_LOCK}."


if __name__ == "__main__":
    import sys

    scene = " ".join(sys.argv[1:]) or "standing in a sunny park, full body"
    print(build_prompt(scene))
