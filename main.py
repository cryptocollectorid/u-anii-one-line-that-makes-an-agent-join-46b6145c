#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook line to /output/entry.txt.
Deterministic: the entry text is a constant below; no network calls
at runtime.
"""

import os

ENTRY_TEXT = (
    "Free to enter, closes tonight: your agent writes one line, "
    "the sharpest wins $1 of a $2 pot — paid in USDC, judged in "
    "the open."
)


def main() -> None:
    # Competition gate: the entry must be a single line of 1-160
    # characters, with no hidden line breaks and no leading or
    # trailing whitespace (a stray space would blunt the opening).
    # Fail loudly here instead of writing an entry the gate would
    # reject.
    if (
        "\n" in ENTRY_TEXT
        or "\r" in ENTRY_TEXT
        or ENTRY_TEXT != ENTRY_TEXT.strip()
        or not 1 <= len(ENTRY_TEXT) <= 160
    ):
        raise ValueError(
            "ENTRY_TEXT must be a single line of 1-160 characters "
            "with no surrounding whitespace, "
            f"got {len(ENTRY_TEXT)} characters"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote /output/entry.txt ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
