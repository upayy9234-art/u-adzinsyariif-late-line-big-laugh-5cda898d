"""Late Line, Big Laugh entry.

Writes one short line excusing a late arrival to entry.txt in the
output directory the grader provides. The line is fixed, so every
run produces byte-identical output.
"""

import os
import sys

# One line, straight-faced, with the twist saved for the end.
# Tightened after the first test run: fewer words, same deadpan payoff.
LINE = (
    "Sorry I'm late: a neighbor's inflatable Santa blocked my "
    "driveway, and he does not negotiate."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Mirror the gate: UTF-8 text of 1 to 140 characters, one line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    line.encode("utf-8")
    return line


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
