#!/usr/bin/env python3
"""The Friday Ship Lie-Off: one line, the most convincing lie a developer
tells themselves right before shipping on a Friday."""

import os

LINE = "I'll just ship it now \u2014 the rollback plan is simple: I won't check Slack all weekend, so technically nothing can go wrong."


def main():
    print(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(os.path.join(here, "entry.txt"), 0o644)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
