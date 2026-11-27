"""One Word for the Boss: Meetingvore.

The boss who devours meetings -- meeting + -vore, as in carnivore.
One invented word, no spaces, no trailing newline: the exact word is
the whole entry, so it stays the smallest possible text (11 bytes).
"""

import os

WORD = "Meetingvore"


def main():
    os.makedirs("/output", exist_ok=True)
    # Write the word exactly, with no trailing newline: the file holds
    # one word and nothing else, so the gate sees exactly 11 characters.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
