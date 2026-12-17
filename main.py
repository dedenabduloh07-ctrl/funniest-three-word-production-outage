# SPDX-License-Identifier: MIT
"""The Funniest Three-Word Production Outage Alert — make.fun entry.

Writes one line to /output/entry.txt using only the Python standard
library, byte for byte the same on every run.
"""
import os

LINE = 'Intern Deployed Friday (the button was shiny)'


def main() -> None:
    assert 1 <= len(LINE) <= 139
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
