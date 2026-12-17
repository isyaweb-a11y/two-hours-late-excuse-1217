#!/usr/bin/env python3
"""Two hours late, one perfect excuse — written to /output/entry.txt."""
import os

EXCUSE = "Boss, I set three alarms; all three unionized and walked out. I'm awake, ashamed, and bringing apology pastries."

def main():
    text = EXCUSE.strip() + "\n"
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

# Reparations in pastry form are non-negotiable.
if __name__ == "__main__":
    main()
    print("excuse sent; pastries pending")
