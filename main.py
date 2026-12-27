#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes a single line (200 characters or fewer) to /output/entry.txt
for the make.fun judge. The line is built in the order a cook needs
it: the fat on the crust, the bread, the secret smear, the cheese
blend and its weight, the pan, the low heat and timing, and finally
the rack rest that keeps the crust shattering instead of steaming
soft on a plate.
"""

import os

# Four beats: crust / filling / pan / rest.
CRUST = "Clarified butter outside thick sourdough"
FILLING = "inside, a whisper of Dijon under 60g grated Comté and sharp cheddar"
PAN = "cast iron, low heat, 4 minutes a side"
REST = "then 1 minute on a rack for a shattering crust"

LINE = f"{CRUST}; {FILLING}; {PAN}, {REST}."


def check(line):
    """The contest gate, checked before anything is written."""
    assert 1 <= len(line) <= 200, f"{len(line)} characters, over the 200 cap"
    assert "\n" not in line, "the recipe must be one line"
    assert line == line.strip(), "no leading or trailing space"
    for detail in ("sourdough", "Comté", "cheddar", "butter",
                   "low heat", "4 minutes", "rack"):
        assert detail in line, f"missing concrete detail: {detail}"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
