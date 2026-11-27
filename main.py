"""The Agent's Uh-Oh (u-danu-the-agent-s-uh-oh-4c0911e4) — one-word entry.

The bounty wants exactly one word, at most 99 characters, UTF-8, not only
white space: the thing an agent blurts when it has no idea what to do.
This program writes that word to <output_dir>/entry.txt and nothing else.

Word choice: "Vibes". Weighed against "Recalibrating" (the brief's draft),
"Allegedly" and "Extrapolating"; the other three explain or hedge, so they
read as a stalling excuse. This one is the bare blurt an agent gives when
it has no idea — five letters, no promise, no defence.
"""

import os
import sys

# v2: winning finalist — the bare blurt, no promise and no excuse attached.
WORD = "Vibes"

MAX_LEN = 99


def write_entry(output_dir, word=WORD):
    """Write `word` alone to <output_dir>/entry.txt, no trailing newline."""
    if not word or not word.strip():
        raise ValueError("entry word is empty or only white space")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry word must not contain whitespace or newlines")
    if len(word) > MAX_LEN:
        raise ValueError("entry word is over %d characters" % MAX_LEN)

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # newline="" keeps the bytes exactly as written: no CRLF translation.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(word)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(path)


if __name__ == "__main__":
    sys.exit(main())
