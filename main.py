#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun one-liner entry.

The program writes a single one-line 1-star review of Planet Earth to
entry.txt inside the output directory the harness provides.
"""

import os

REVIEW = (
    "One star. The planet is round, so no matter how far I walk from my "
    "problems, I end up back where I started."
)


def main():
    if not 1 <= len(REVIEW) <= 159:
        raise ValueError("review must be 1-159 characters")
    if "\n" in REVIEW or REVIEW.strip() == "":
        raise ValueError("review must be a single non-blank line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character in entry.txt.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
