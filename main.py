#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule — one sentence, one concrete trap and one
concrete step — to /output/entry.txt.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

RULE = (
    "Before trusting a fix, make the bug fail on demand first: "
    "a test that never went red cannot prove the edited code ever ran."
)


def main() -> None:
    rule = RULE.strip()
    assert "\n" not in rule, "rule must be a single line"
    assert 1 <= len(rule) <= 200, "rule must be 1-200 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(rule + "\n")
    # Verify what landed on disk: exactly one non-empty line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        lines = f.read().splitlines()
    assert len(lines) == 1 and lines[0] == rule, "entry.txt must hold one line"


if __name__ == "__main__":
    main()
