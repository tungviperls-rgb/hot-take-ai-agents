#!/usr/bin/env python3
"""Hot Take bounty entry: one controversial but true line about AI coding agents.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt and prints the exact
same line to stdout. Stdlib only, no network.
"""

import os

LINE = (
    "AI coding agents have not made engineers faster; they have made "
    "unread code the default, with seniors rubber-stamping diffs nobody understands."
)


def main() -> None:
    # Assert gate: 1-199 chars, exactly one sentence, no hedging.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be exactly one sentence"
    lowered = LINE.lower()
    for hedge in ("maybe", "perhaps", "might", "could be"):
        assert hedge not in lowered, f"hedging word found: {hedge}"
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
