#!/usr/bin/env python3
"""Write the selected one-line cheeseburger recipe for the make.fun harness."""

import os
from pathlib import Path


ENTRY = (
    "Soft bun; griddle 45 g thin beef patty 90 sec/side; melt 1 slice "
    "American cheese; add 2 pickles, 1 tsp diced onion, ketchup, mustard; "
    "paper-wrap 10 sec."
)


def validate_entry(entry):
    """Keep the deterministic payload inside the harness gate."""
    assert "\n" not in entry and "\r" not in entry
    assert 1 <= len(entry) <= 160
    assert entry.strip()


def main():
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
