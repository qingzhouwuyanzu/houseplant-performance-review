#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review — make.fun entry.

Writes exactly one line (1-200 characters) to /output/entry.txt:
the annual performance review a houseplant would file on its owner.
"""
import os

ENTRY = (
    "Exceeds expectations in procurement, fails retention: bought a "
    "younger fern in March, waters her in front of me, and calls it "
    "team building. Recommendation: transfer me to your mother."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
