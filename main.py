# SPDX-License-Identifier: MIT
"""The Funniest Three-Word Production Outage Alert — make.fun entry.

The form is strict: a three-word outage alert, then a brief
parenthetical reason. Three words of incident report, one small
confession — it was Friday, the intern had access, and the deploy
button was, admittedly, very shiny.

Writes the line to /output/entry.txt using only the Python standard
library, byte for byte the same on every run.
"""
import os

LINE = "Intern Deployed Friday (the button was shiny)"


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, newline included.
    assert 1 <= len(LINE) <= 139
    assert LINE.count("(") == 1 and LINE.endswith(")")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
