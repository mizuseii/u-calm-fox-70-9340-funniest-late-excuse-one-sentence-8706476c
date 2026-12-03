#!/usr/bin/env python3
"""Write the funniest one-sentence late excuse to /output/entry.txt.

Entry for make.fun bounty
"Funniest Late Excuse: One Sentence, Judged"
(u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c).

Deterministic: no network, no randomness, no clock. The line is fixed.

Gate: the bounty requires /output/entry.txt to be UTF-8 text of 1 to 199
characters, one sentence. The guard below enforces that bound so a future
edit can never silently break the gate.
"""

import os

# The em dash keeps the excuse one spoken breath; the twist lands in the
# final clause ("caught the bouquet"), which is what the judge rewards.
ENTRY = (
    "Sorry I'm late \u2014 my GPS rerouted me through a wedding, "
    "and the bride wouldn't let me leave until I'd caught the bouquet."
)


def main() -> None:
    # Gate guard: entry must be 1-199 chars, one sentence.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
