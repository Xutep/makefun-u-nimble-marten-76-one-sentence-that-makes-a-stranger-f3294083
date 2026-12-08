#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.

The sentence leans on a small twist: a smile as something happily
contagious, so the stranger's warmth lands as a compliment rather
than a platitude. One sentence, no links, no wallet addresses.
"""

import os

SENTENCE = (
    "If happiness were contagious, your smile just infected a complete "
    "stranger \u2014 and honestly, I hope I never recover."
)

MAX_CHARS = 280


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"sentence must be 1-{MAX_CHARS} chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    lowered = text.lower()
    for banned in ("http://", "https://", "www.", "0x"):
        if banned in lowered:
            raise SystemExit(f"entry must not contain {banned!r}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
