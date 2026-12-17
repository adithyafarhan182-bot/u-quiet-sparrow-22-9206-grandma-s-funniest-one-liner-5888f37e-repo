#!/usr/bin/env python3
"""Grandma's funniest one-liner.

The whole entry is one text message, in her voice: sweet opening,
gentle mischief in the middle, a signed sign-off she would never
leave off. It works in a single read because the stakes are pure
grandma -- not money, not the house, the good china -- and because
the last sentence turns a sweet note into a family competition
she is cheerfully refereeing.
"""

import os

# Her line. Kept as parts so the shape of the text stays visible:
# the endearment, the announcement, the scoreboard, the signature.
OPENING = "Sweetie, "
ANNOUNCEMENT = "my will now says whoever calls me most gets the good china. "
SCOREBOARD = "Your cousin is winning. "
SIGN_OFF = "Love, Grandma"

LINE = OPENING + ANNOUNCEMENT + SCOREBOARD + SIGN_OFF


def output_path() -> str:
    """Where the grader expects the entry, honouring the override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check(line: str) -> str:
    """Return the line unchanged if it passes the gate's shape."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate allows 1..120")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    return line


def main() -> None:
    # Fail loudly here rather than ship an invalid entry if the
    # line ever changes out of the gate's shape.
    line = check(LINE)

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
