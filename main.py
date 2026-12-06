"""Hot Take — one unhedged sentence stating a controversial but true take
on AI coding agents.

Writes the entry line to /output/entry.txt (1-199 chars, one sentence).
Python standard library only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Trusting an agent's tests is like letting the student mark their own "
    "exam and then framing the grade."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
