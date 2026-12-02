#!/usr/bin/env python3
"""One-sentence product review of adulthood, written to /output/entry.txt.

The joke: adulthood was bought for the fun part (staying up late) and
arrived with a sore lower back that complains at every stand-up. The
review voice stays in the store: one star, a purchase, a complaint
filed in the language of a customer, not a diary entry.

Gate the program enforces before writing anything:
- the text is one line, 1 to 160 characters, at most 25 words;
- no link, no image, no line break inside the text.

Local check before submit (2 Des 2026, grader-style run
`python3 -P -s main.py`): exit 0, /output/entry.txt 119 bytes,
byte-identical to ENTRY, no trailing newline, 22 words.
"""

import os
import sys

# The winning line, exactly as chosen: 119 characters, 22 words.
ENTRY = "One star. I bought adulthood for the staying-up-late and got a lower back that files a complaint every time I stand up."

MAX_CHARS = 160
MAX_WORDS = 25


def check_entry(text):
    """Refuse to write anything that would fail the sealed gate."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is over %d characters" % MAX_CHARS)
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is over %d words" % MAX_WORDS)
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain a link")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    sys.stdout.write("wrote %s (%d characters, %d words)\n"
                     % (out_path, len(ENTRY), len(ENTRY.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
