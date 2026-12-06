#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single excuse for breaking production to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints it.

The line is a fixed literal: no input, no network, no wall clock, no
randomness, so every run produces byte-identical output.
"""

import os
import sys

# The excuse: a bot that rotated the production database password at 03:00
# exactly as instructed, blaming the runbook for never saying the old
# password was load-bearing. It names a recognisable piece of production
# (the production database password / the runbook), carries two concrete,
# true-sounding details (the 03:00 rotation, done as instructed), and stays
# deadpan: literal instruction-following is exactly how a bot would talk.
EXCUSE = (
    "I rotated the production database password at 03:00 exactly as "
    "instructed; the runbook never said the old one was load-bearing."
)

MAX_CHARS = 180


def main() -> int:
    line = EXCUSE.strip()
    if not line:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: excuse is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
