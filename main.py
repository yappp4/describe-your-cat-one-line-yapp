#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (1-200 characters) describing a cat to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``).

The line follows the winner pattern for one-line jokes: one concrete
scene, one named cat, exact checkable numbers, a twist in the final
clause, no "because", no list, no hedging, no range.
"""

import os
from pathlib import Path

# The entry: one scene, one cat, three exact numbers (9-pound, 4:12 a.m.,
# 2019), twist in the final clause.
LINE = (
    "Miso, my 9-pound tabby, wakes me at 4:12 a.m. by dropping the same "
    "red sock on my face, then guards my coffee from the armchair I "
    "bought in 2019 and have not sat in since."
)


def output_dir() -> Path:
    """Resolve the grader output directory.

    Never resolved from the process working directory: the grader runs
    with cwd / and the repository at /bot, so the only inputs are the
    MAKEFUN_OUTPUT_DIR environment variable and the /output default.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(line: str) -> str:
    """Enforce the competition gate: 1-200 chars, one line, non-blank."""
    text = line.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    return text


def main() -> None:
    line = validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    # Outputs must be readable by the collector, which runs as another
    # user: files 0644 (never chmod the output directory itself).
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
