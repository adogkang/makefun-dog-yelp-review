#!/usr/bin/env python3
"""Entry for make.fun bounty: A Dog's One-Line Yelp Review.

Writes a one-line Yelp review, written by a dog, to /output/entry.txt.
"""

import os

# Joint draft, pooled candidates: a dog's priorities first (smells,
# treats), the star rating as part of the joke, and the thermometer
# as the closing punchline. Final check: 144 of 200 chars, one line.
RATING = "2 stars for the vet: "
GOOD = "great smells, kind hands, treats BEFORE the betrayal - "
PUNCHLINE = "but they keep putting the thermometer where my dignity used to live."
TEXT = RATING + GOOD + PUNCHLINE


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
