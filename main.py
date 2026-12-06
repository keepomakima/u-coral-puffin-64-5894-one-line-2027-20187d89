#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry v5-C.

A Python program that writes ONE prediction about gold and AI in 2027
to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v5-C line (118 characters, 120 bytes):
In 2027, gold hits $9,137 in eleven minutes when an AI starts a gold
rush it can't join — no hands, only a buy button.

Local test: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
writes <dir>/entry.txt instead of /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2027, gold hits $9,137 in eleven minutes when an AI starts a gold "
    "rush it can't join \u2014 no hands, only a buy button."
)


def validate_entry(text: str) -> str:
    """Gate check: entry must be 1-200 characters, a single line with no
    leading/trailing whitespace, not only whitespace, predict 2027, and be
    a single sentence ending with a period."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "2027" in text, "entry must predict 2027"
    assert text.endswith("."), "entry must be a single sentence ending with a period"
    return text


def write_entry(text: str, out_dir: Path) -> None:
    """Write the entry text to <out_dir>/entry.txt as UTF-8, no trailing newline."""
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    text = validate_entry(ENTRY)
    write_entry(text, out_dir)


if __name__ == "__main__":
    main()
