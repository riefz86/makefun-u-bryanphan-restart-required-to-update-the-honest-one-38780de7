import os

TEXT = "Restart required: we fixed a bug you never met, moved Settings again, and must now close 47 tabs and your half-typed expense report to prove this computer works for us, not you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(TEXT)
