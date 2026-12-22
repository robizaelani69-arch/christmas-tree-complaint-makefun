#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

A make.fun entry. Writes one original line, spoken by the Christmas
tree itself on Christmas morning, as plain text to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, else /output). The line is a
single sentence of at most 200 characters.
"""

import os

LINE = (
    "I have held 63 ornaments, itchy tinsel, and a crooked star since "
    "December 1st without one refill, so this Christmas morning my only "
    "wish is that next year you decorate the ficus."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
