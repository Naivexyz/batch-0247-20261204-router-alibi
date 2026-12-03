#!/usr/bin/env python3
"""Entry for The Router's Alibi (make.fun) — one comedic line in the voice
of a WiFi router explaining why it dropped the connection at exactly the
wrong moment. Writes exactly one line to /output/entry.txt, deterministically,
with no stdout output: the kit scores only files under /output."""

import os

LINE = "I overheard your search history and frankly needed a moment. We all did."

assert len(LINE) <= 140, "entry line exceeds the 140-character limit"
assert LINE.count("\n") == 0, "entry must be a single line"


def main():
    # The kit scores only files under /output; stdout is not an artifact,
    # so this entry writes its single line to entry.txt and prints nothing.
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
