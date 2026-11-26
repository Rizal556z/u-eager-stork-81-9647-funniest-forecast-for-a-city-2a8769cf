#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes a single weather forecast (at most 120 characters) for a city
that does not exist to /output/entry.txt.
"""

import os

ENTRY = (
    # Nimbostratus Falls is an invented city; the forecast's joke is
    # the weather itself — rain falling the wrong way up.
    "Nimbostratus Falls: today, rain falls upwards; "
    "umbrellas on standby, hats optional, gravity under review."
)


def main():
    # The gate allows 1 to 120 characters of UTF-8 text, one line.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
