#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes a single excuse line (92 characters) for the moment the printer
dies with a deadline on the line, to /output/entry.txt.

Standard library only. Deterministic. No network access.
"""

import os

ENTRY = "It printed 47 pages, then stopped on the last one \u2014 it read my report and disagrees with it."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
