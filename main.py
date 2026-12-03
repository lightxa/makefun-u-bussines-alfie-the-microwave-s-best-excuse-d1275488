#!/usr/bin/env python3
"""The Microwave's Best Excuse - a one-line make.fun entry.

Writes a single deadpan excuse, in the microwave's own voice, to
entry.txt inside the output directory. Pure stdlib, deterministic,
no network.
"""

import os

ENTRY = (
    "I've retired from heating and gone full museum "
    "\u2014 I now slowly rotate your burrito under my light "
    "so you can admire it cold from every angle"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
