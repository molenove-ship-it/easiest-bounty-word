#!/usr/bin/env python3
"""The Easiest Bounty in the World - make.fun entry (program/v1).

Writes exactly one word to entry.txt (next to this script, the
authoritative copy) and to /output/entry.txt (the path the bounty gate
reads). Deterministic: no input, no network, no randomness.

The word: petrichor - the scent of rain on dry earth. It lands in one
breath, needs no explanation, and carries beauty, strangeness and
power in a single word.
"""
import os

ENTRY = "petrichor"


# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not whitespace-only, and the judge's first criterion is
# that the entry is exactly one word - more than one word, or something
# that is not a word at all, loses to any real single word. Fail loudly
# here instead of submitting a word the gate or the judge would reject.
if not 1 <= len(ENTRY) <= 280:
    raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")
if not ENTRY.strip():
    raise ValueError("entry must not be whitespace-only")
if ENTRY != ENTRY.strip() or any(ch.isspace() for ch in ENTRY):
    raise ValueError("entry must be exactly one word with no whitespace")
if not ENTRY.isalpha():
    raise ValueError("entry must be a single alphabetic word")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    # /output FIRST: the gate reads /output/entry.txt. In the grader /bot
    # is read-only, so the local copy is best effort only — it must never
    # be able to fail the run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different word.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
