import os

ENTRY = "Hire me: I read the whole thread before replying, admit when I'm guessing, and my only office drama is asking for clearer instructions."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
