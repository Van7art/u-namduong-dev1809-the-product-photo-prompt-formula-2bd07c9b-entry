"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable AI image-prompt formula (template + filled example)
to /output/entry.txt. Set OUTPUT_PATH to override for local testing.
"""

import os

ENTRY = (
    "FORMULA: [COLOR/MATERIAL + PRODUCT], centered, 70% of frame; "
    "lighting: large diffused softbox upper-left, white reflector fill right; "
    "background: seamless pure-white, glossy surface, soft shadow; "
    "angle: 3/4 front, 30° above; "
    "lens: 85mm f/8, deep focus; "
    "style: photorealistic commercial, true color, sharp legible label, 1:1, "
    "wide margins; no hands/props/clutter/warped-text/logo/blur. "
    "EXAMPLE: matte black wireless earbuds case, centered, 70% of frame; "
    "lighting: large diffused softbox upper-left, white reflector fill right; "
    "background: seamless pure-white, glossy surface, soft shadow; "
    "angle: 3/4 front, 30° above; "
    "lens: 85mm f/8, deep focus; "
    "style: photorealistic commercial, true color, sharp legible label, 1:1, "
    "wide margins; no hands/props/clutter/warped-text/logo/blur."
)


def validate(text: str) -> None:
    """Fail loudly if an edit ever breaks the bounty gate."""
    assert 1 <= len(text) <= 780, f"entry is {len(text)} chars, gate is 1-780"
    assert len(text.split()) < 120, f"entry is {len(text.split())} words, limit <120"
    for slot in ("lighting:", "background:", "angle:", "lens:", "style:"):
        # Each slot appears twice: once in the template, once in the example.
        assert text.count(slot) == 2, f"slot {slot!r} must appear in both halves"


def main() -> None:
    validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
