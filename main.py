#!/usr/bin/env python3
"""Two hours late, one perfect excuse — written to /output/entry.txt."""
import os

EXCUSE = "Boss, I set three alarms; all three unionized and walked out. I'm awake, ashamed, and bringing apology pastries."

MAX_CHARS = 180
MAX_WORDS = 25
OUT = "/output/entry.txt"


def main():
    text = EXCUSE.strip() + "\n"
    words = len(text.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(text)} chars, outside the 1-{MAX_CHARS} gate")
    if words > MAX_WORDS:
        raise SystemExit(f"excuse is {words} words, over the {MAX_WORDS}-word gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT} ({len(text)} chars)")

# Reparations in pastry form are non-negotiable.
if __name__ == "__main__":
    main()
    print("excuse sent; pastries pending")
