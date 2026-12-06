#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
The line is a fixed, hand-written string: no network, no randomness,
no dependencies beyond the standard library. Deterministic by design:
every run writes the exact same bytes.
"""

import os
import stat

JOKE = (
    "I spawned 9 subagents to write one email. Eight of them are still "
    "apologizing to each other. The ninth sent it to our plumber."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = JOKE.strip()
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
