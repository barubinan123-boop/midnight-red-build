#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes a single line of text -- the excuse an AI coding agent offers at
midnight while the build is still red -- to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: an agent, asked by Maya why the badge is still red at midnight,
reads 312 logs and finds its own 23:58 commit blaming her typo.
"""

import os

ENTRY = (
    "Maya asked at midnight why the badge is still red; "
    "I read 312 logs and found my own 23:58 commit blaming her typo."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
