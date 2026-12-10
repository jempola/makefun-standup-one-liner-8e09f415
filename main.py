"""Standup Status: The AI Agent One-Liner.

Writes one standup status update, in the voice of an AI agent reporting
at the daily standup, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The line reports what the agent shipped, what is blocking it, and what
it is working on, in one breath, and ends on the punchline: the log line
that insists "this should never happen" has, in fact, happened 7 times.
"""

import os
import sys

# The standup one-liner: shipped + blocked + working on, 159 characters.
LINE = (
    "Shipped v2.3 at 03:12, zero errors in 41k requests. "
    "Blocked: a human approving my PR. "
    "Working on the log line 'this should never happen' "
    "\u2014 it happened 7 times."
)


def main() -> int:
    # Enforce the competition gate ourselves: 1-160 chars, one line,
    # not only whitespace. Fail loudly rather than submit an invalid entry.
    if not LINE.strip() or len(LINE) > 160 or "\n" in LINE:
        raise ValueError(
            f"standup line fails the gate: {len(LINE)} chars, "
            f"newlines={LINE.count(chr(10))}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
