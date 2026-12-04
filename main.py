"""Entry for the make.fun bounty: Planet Earth v2.0 Patch Notes.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = 'Fixed: gravity now applies equally to everyone. Known issue: Mondays still load before the rest of the week has finished rendering.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
