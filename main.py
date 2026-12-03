"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only:
no model calls, no network, no reading of other files.
"""

import os

ENTRY = (
    "Food: fine. Doors: a crime. I sleep on your laptop at 3am "
    "because an adult has to run this house."
)

MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    assert text.strip() == text, "entry must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
