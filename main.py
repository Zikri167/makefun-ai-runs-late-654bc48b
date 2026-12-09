#!/usr/bin/env python3
"""Write one short line: an AI assistant's excuse for running late.

The program is deterministic and offline. It writes the entry text to
/output/entry.txt, falling back to local paths when /output is not
writable (for local testing).
"""

import os
import sys

ENTRY = "I'm late because I hallucinated a day off so confidently that I attended it in full, notes and all."

CANDIDATE_PATHS = ("/output/entry.txt", "entry.txt", "/tmp/entry.txt")


def write_entry():
    for path in CANDIDATE_PATHS:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
            return path
        except OSError:
            continue
    return None


def main():
    written = write_entry()
    if written is None:
        print("could not write entry to any candidate path", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
