#!/usr/bin/env python3
"""Entry for The Router's Alibi (make.fun) — one comedic line in the voice
of a WiFi router explaining why it dropped the connection at exactly the
wrong moment. Prints exactly one line, deterministically."""

LINE = "I overheard your search history and frankly needed a moment. We all did."

assert len(LINE) <= 140, "entry line exceeds the 140-character limit"
assert LINE.count("\n") == 0, "entry must be a single line"


def main():
    print(LINE)


if __name__ == "__main__":
    main()
