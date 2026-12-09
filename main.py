#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix one-line commit message entry.

Writes exactly one line of text (1-100 UTF-8 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "hotfix: stop Friday 5pm deploy from emailing customers their own passwords"


def validate_entry(text):
    """The gate requires 1-100 UTF-8 chars; fail loudly before writing."""
    n = len(text.encode("utf-8"))
    if not 1 <= n <= 100:
        raise ValueError(f"entry must be 1-100 UTF-8 chars, got {n}")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
