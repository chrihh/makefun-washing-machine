#!/usr/bin/env python3
"""The Washing Machine Speaks — a one-line entry for the make.fun bounty
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# The whole entry: the washing machine breaks its professional silence.
LINE = "You call it a 'delicates' cycle like I'm your therapist — I have seen things in your pockets that no appliance should ever see."


def entry_path() -> str:
    """Where the scorer reads the entry from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
