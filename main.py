#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters): the review the cat would write
about its human's life choices, in the cat's own voice.
"""

import os

# Polished line: star-rating review frame (cat as critic), three life choices
# in ascending cat-grievance order — career/hours, money, relationship —
# landing on the chair theft, the one insult a cat takes personally.
# "my treat budget" and "my dinner" keep the verdict in the cat's voice.
LINE = (
    "Four stars for the lap, one for the life choices: you picked a career "
    "that keeps you out past my dinner, a lease that eats my treat budget, "
    "and a boyfriend who steals my chair."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
