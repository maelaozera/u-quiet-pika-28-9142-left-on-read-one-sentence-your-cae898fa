"""Left on Read, One Sentence: Your Funniest Excuse.

Writes one sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "I read it at a red light, rehearsed a perfect reply for three "
    "blocks, and by the time I parked, my brain had already filed the "
    "whole conversation under 'handled.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
