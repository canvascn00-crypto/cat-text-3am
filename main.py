#!/usr/bin/env python3
"""cat-text-3am — entry program. Writes the entry text to /output/entry.txt deterministically."""
import os
TEXT = "good news: i caught the moth. bad news: it's in your shoe now. you're welcome."
def main() -> None:
    assert 1 <= len(TEXT) <= 120 and TEXT.strip() == TEXT
    assert '\n' not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
if __name__ == "__main__":
    main()
