#!/usr/bin/env python3
"""One-line late excuse: the cat toll booth.

Beats:
  SETUP - five alarms, clothes laid out, left early (the perfect morning)
  TURN  - the neighbour's cat sits on the car like a furry toll booth
  PUNCH - it only accepts payment in chin scratches
"""

import os

SETUP = "I set five alarms, laid out my clothes, and left early"
TURN = "then my neighbor's cat sat on my car like a furry toll booth"
PUNCH = "and it only accepts payment in chin scratches."

LINE = f"{SETUP} — {TURN}, {PUNCH}"


def check_line(line):
    """Guard: exactly one line, 1-200 chars, non-blank."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    assert line.strip(), "entry must not be blank"
    return line


def main():
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
