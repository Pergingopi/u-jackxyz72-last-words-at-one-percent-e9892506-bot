#!/usr/bin/env python3
"""Last Words at One Percent.

Publishes one line -- the last words of a phone battery at 1%, spoken
to its owner before the screen goes black -- as /output/entry.txt.
"""

import os
import sys
from pathlib import Path

LAST_WORDS_TEXT = "The charger was three feet away the whole time. I died anyway. This is on you."

GATE_MIN = 1
GATE_MAX = 200
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT = "/output"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"


def resolve_output_dir() -> Path:
    """Where the last words go; overridable for local runs."""
    return Path(os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT))


def faults(text: str) -> list:
    """Every gate violation in the candidate line, empty when it passes."""
    found = []
    clean = text.strip()
    if len(clean) < GATE_MIN:
        found.append("last words are empty")
    if len(clean) > GATE_MAX:
        found.append(f"last words are {len(clean)} chars, over the {GATE_MAX} cap")
    if clean != text:
        found.append("last words have leading or trailing whitespace")
    if "\n" in clean or "\r" in clean:
        found.append("last words span more than one line")
    return found


def publish_line(text: str, directory: Path) -> Path:
    """Write the validated line into the output dir (dir itself untouched)."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def run() -> int:
    bad = faults(LAST_WORDS_TEXT)
    if bad:
        print("invalid last words: " + "; ".join(bad), file=sys.stderr)
        return 1
    publish_line(LAST_WORDS_TEXT.strip(), resolve_output_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
