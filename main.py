#!/usr/bin/env python3
"""The One Percent Excuse — entry program.

Writes a single original funny line (max 200 characters) to
/output/entry.txt. The line is the excuse a laptop gives for dying
at one percent battery, spoken by the laptop itself.

The joke: every laptop owner knows the mystery that one percent
can last twenty minutes. Here the laptop takes credit for it —
it stretched that last percent out on purpose, out of pure spite,
then signs off with fake politeness ("You're welcome. Goodbye.").
The comic turn is the laptop as a petty, dramatic employee quitting
on its own terms, not a machine begging for a charger.
"""

import os

LINE = "I stretched one percent into twenty minutes out of pure spite. You're welcome. Goodbye."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Gate: entry must be UTF-8 text of 1-200 characters, a single
    line, and not only whitespace. Returns the line unchanged when
    it passes, otherwise raises ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(line)
        )
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back: what the grader sees must be byte-identical to the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back failed: entry.txt differs from the line")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()
