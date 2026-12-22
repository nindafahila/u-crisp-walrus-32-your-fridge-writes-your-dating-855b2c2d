#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile.

Writes one line to <output>/entry.txt: the fridge, writing its owner's
dating profile in earnest from what is actually inside it -- he cooks
twice a year, keeps fourteen hot sauces and no eggs, and the fridge
itself is the light of his life, because it only turns on when he
opens up. One sentence, inside the gate's 200 characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "A great catch: cooks twice a year, owns fourteen hot sauces and "
    "no eggs, and I'm the light of his life — I only turn on when "
    "he opens up."
)


MAX_CHARS = 200  # the gate's limit for this bounty; ENTRY is 137 chars


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY  # exactly one line
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
