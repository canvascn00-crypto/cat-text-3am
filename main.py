#!/usr/bin/env python3
"""cat-text-3am — entry program.

Writes the final one-line cat text to /output/entry.txt.
The text is fixed and deterministic: no clock, no randomness,
no network and no input files are involved.
Running it twice produces byte-identical output.
The joke keeps the cat's proud first-person voice: good news,
bad news, and a smug little sign-off at 3 a.m.
"""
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

# Entry notes:
# - Output path is fixed by the competition harness.
# - File mode is set explicitly so the grader can read it.
# - The one-liner itself lives in the ENTRY constant above.
# - Candidate comparison is documented in candidates.md.
# - Review and acceptance records live outside this repository.
