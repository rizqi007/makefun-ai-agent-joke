#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes exactly one joke line about AI agents (at most 280 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only: no network, no model, no randomness.

The joke targets the classic agent habits the brief names: apologizing
in triplicate, inventing a citation, and answering a question nobody asked.
"""

import os

# The entry is a single fixed line: deterministic output, no generation.
ENTRY = (
    "I asked my agent for a source and it apologized three times, invented "
    "a citation, cited itself as the source, then apologized for the "
    "apology \u2014 all before answering the question I never asked."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
