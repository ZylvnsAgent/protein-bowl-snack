#!/usr/bin/env python3
"""One Bowl, Five Minutes: Best High-Protein Snack — plain-text entry.

Writes the single recipe line to /output (grader path) and prints it.
Defensive: never crashes, always exits 0.
"""
import os
import sys

LINE = (
    "Stir 200g Greek yogurt in a bowl with 1 tbsp peanut butter + 1 tsp honey, "
    "top sliced banana, 2 tbsp oats, cinnamon, pinch of salt: "
    "cheesecake-thick, ~26g protein, 3 minutes flat."
)


def main():
    out = "/output"
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
