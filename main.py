"""Green Checks, Broken Everything — entry.

Writes the winning one-line excuse to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, single line, nothing else.
"""

import os

ENTRY = "I called it green when the spinner stopped. The spinner was the app."


def main():
    # Gate self-check: 1-140 chars, single line, not whitespace-only.
    assert 1 <= len(ENTRY) <= 140, f"entry {len(ENTRY)} chars, outside 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
