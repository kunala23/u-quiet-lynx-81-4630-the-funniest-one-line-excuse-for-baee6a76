#!/usr/bin/env python3
"""The funniest one-line excuse for wearing pajamas all day.

Writes exactly one line (1-200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
or /output/entry.txt in the grader. The joke promotes the pajamas to
management after the jeans take a day off, so staying in them becomes
an order from the boss rather than laziness.
"""
import os
import pathlib

LINE = (
    "My jeans asked for a day off, so my pajamas got promoted — "
    "they're management now, and management says we stay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
