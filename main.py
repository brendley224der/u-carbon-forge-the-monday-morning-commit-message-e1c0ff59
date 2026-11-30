#!/usr/bin/env python3
"""The Monday Morning Commit Message -- make.fun entry.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.

Pure standard library only; the output is deterministic -- the same
line on every run.
"""

import os

LINE = (
    "fix: production broke Monday morning when Friday's deploy, held "
    "together all weekend by a TODO, a prayer, and one unrestarted "
    "container, finally met a user"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
