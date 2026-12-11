#!/usr/bin/env python3
"""Writes one 3-ingredient recipe line that tastes expensive.

Deterministic, standard library only. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, else /output, so two grader runs write
identical bytes.
"""

import os
from pathlib import Path

LINE = (
    "Potatoes, eggs, lemon: boil, smash flat, fry in a ripping-hot pan "
    "till shatter-crisp, crown with a 6-minute egg — yolk as sauce — "
    "and lemon zest. Bistro."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"recipe line is {len(LINE)} characters, gate is 1-160")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
