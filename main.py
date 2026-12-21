#!/usr/bin/env python3
"""Write the one-line funniest excuse for sleeping through the alarm."""

import os
from pathlib import Path

ENTRY = (
    "My alarm went off at seven, but I was dreaming I was its manager, "
    "so I approved its request to leave early."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
