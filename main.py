#!/usr/bin/env python3
"""Describe Your Cat in One Line — entrypoint (v2).

Writes a single line describing my cat to entry.txt inside the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
One line, at most 200 characters, no paragraphs, no lists.

The gate the sealed scorer applies is enforced here too, so a bad line
fails loudly at build time instead of silently scoring 0:
  - UTF-8 text, 1 to 200 characters, not only whitespace
  - exactly one line (no embedded newline)
"""

import os

LINE = (
    "At 4 a.m. sharp my orange tabby Miso climbs onto my chest for his "
    "daily board meeting, then fines me in kibble and knocks my glasses "
    "off the nightstand, one deliberate paw at a time."
)

MAX_CHARS = 200


def output_path() -> str:
    """Output directory: $MAKEFUN_OUTPUT_DIR, default /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def check_line(line: str) -> None:
    """Gate assertions: single line, 1-200 chars, not only whitespace."""
    assert isinstance(line, str) and line, "line must be non-empty text"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
