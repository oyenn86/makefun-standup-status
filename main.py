"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update, in the voice of an AI
agent reporting at the daily standup, to /output/entry.txt.

The line reports what the agent shipped, what it is working on, and
what is blocking it -- with a real punchline that pays off.
"""

import os
import sys

# The winning line (131 characters, no trailing newline).
LINE = (
    "Yesterday: 47 commits, 0 meetings attended in person. "
    "Today: debugging my own logs. "
    "Blocked: the API that returns 200 and means no."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 160):
        print(f"error: line is {len(text)} characters, must be 1-160",
              file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("error: line must be a single line with no extra whitespace",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
