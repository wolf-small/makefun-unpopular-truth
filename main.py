import os

ENTRY = (
    "Most people don't want honest feedback; they want their own opinion "
    "repeated back to them in a more confident voice."
)

# Gate self-check: exactly one sentence, 1 to 200 characters.
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
