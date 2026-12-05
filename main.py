#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
Gate (kit RULES.txt "The gate"): UTF-8 text, 1-280 characters,
not only whitespace, a single line. No trailing newline: the file
is byte-identical to ENTRY.
"""

import hashlib
import os

ENTRY = "I trained an AI on my dating history, and now it ghosts me in 47 languages."
# Why this joke: the setup names a relatable AI act (training on personal
# data); the punchline flips it — the model learned the worst human habit
# (ghosting) and scales it absurdly (47 languages). Short, ASCII-only,
# one line, no explanation needed.


def main():
    # Gate checks mirror the sealed scorer exactly: length in characters,
    # non-whitespace, single line. Any failure here is a loud local error
    # instead of a silent 0 on the server.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    print(
        "wrote /output/entry.txt: %d chars, %d bytes, md5 %s"
        % (len(ENTRY), len(data), hashlib.md5(data).hexdigest())
    )


if __name__ == "__main__":
    main()
