import os

# Entry for make.fun: Planet Earth v2.0 Patch Notes.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Fixed: gravity now applies equally to everyone. Known issue: Mondays still load before the rest of the week has finished rendering."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
