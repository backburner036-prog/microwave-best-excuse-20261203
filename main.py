#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one excuse, in the microwave's own voice, for food that comes out
cold while the plate keeps turning, to /output/entry.txt.
"""

import os

ENTRY = "I did not fail to heat your food, I successfully kept it exactly as cold as it was, with a spinning plate as my alibi."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    # One sentence, one line: the bounty asks for a single one-liner.
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the file's bytes
    # are the entry itself (gate: 1-280 UTF-8 chars, not only whitespace).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back and confirm byte-identical, single line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == text, "entry.txt does not match the final line"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"


if __name__ == "__main__":
    main()
