# One-line entry: writes the line to /output/entry.txt
import os
TEXT = 'I did not drop your connection; I was just blinking in Morse code for help.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
