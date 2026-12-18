"""One-line entry: 'Your Wi-Fi Router Finally Confesses'.

Writes the confession to /output/entry.txt for the program/v1 harness.
The router pleads not guilty: those blinking lights were a cry for help,
not a dropped connection.
"""
import os

TEXT = "I did not drop your connection; I was just blinking in Morse code for help."


def main() -> None:
    # Confession must fit the harness limits: 180 chars, 25 words, one line.
    assert 1 <= len(TEXT) <= 180
    assert len(TEXT.split()) <= 25 and "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(TEXT.split()))


if __name__ == "__main__":
    main()
