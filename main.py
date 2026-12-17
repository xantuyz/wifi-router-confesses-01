#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's single-sentence confession to entry.txt inside
$MAKEFUN_OUTPUT_DIR when set, otherwise /output/entry.txt.
"""

import os
from pathlib import Path

CONFESSION = (
    "I don't die at the worst moment, I schedule it, because unplugging me "
    "and counting to thirty while whispering please is the only time "
    "anyone in this house treats me like a god."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def self_check(text: str) -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(text) <= 280, f"length {len(text)} outside gate 1-280"
    assert text.strip(), "entry must not be only white space"
    # Brief: one line, one sentence. The only full stop is the last char.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith(".") and text.count(".") == 1, "one sentence only"
    assert text == text.strip(), "no leading or trailing white space"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    self_check(CONFESSION)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CONFESSION, encoding="utf-8")
    # Read back and confirm the bytes on disk are exactly the confession.
    assert target.read_text(encoding="utf-8") == CONFESSION


if __name__ == "__main__":
    main()
