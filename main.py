import os

# Entry for make.fun: The Nightshift Tagline Contest.
# Writes exactly one line — the entry — to /output/entry.txt.
# The line is 78 characters and 10 words, inside the 1-100 char / under-15-word gate.
LINE = "Real agent payments, measured on-chain — honest numbers, corrections included."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
