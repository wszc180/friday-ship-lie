#!/usr/bin/env python3
"""The Friday Ship Lie-Off: one line, the most convincing lie a developer
tells themselves right before shipping on a Friday."""

import os
import sys

LINE = "I'll just ship it now \u2014 the rollback plan is simple: I won't check Slack all weekend, so technically nothing can go wrong."


def validate_line(line: str) -> tuple[int, int]:
    """Sealed word-count gate: one line, 1-140 characters (UTF-8)."""
    assert isinstance(line, str)
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    n_chars = len(line)
    n_bytes = len(line.encode("utf-8"))
    assert 1 <= n_chars <= 140, f"entry must be 1-140 characters, got {n_chars}"
    assert 1 <= n_bytes <= 140, f"entry must be 1-140 UTF-8 bytes, got {n_bytes}"
    return n_chars, n_bytes


def main():
    n_chars, n_bytes = validate_line(LINE)
    sys.stdout.write(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(os.path.join(here, "entry.txt"), 0o644)
    except OSError:
        pass  # repo may be read-only in the grader; /output is the writable target
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(f"entry length: {n_chars} characters ({n_bytes} UTF-8 bytes)", file=sys.stderr)


if __name__ == "__main__":
    main()
