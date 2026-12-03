"""One-Star Earth: an alien tourist's one-star review of planet Earth.

Writes the review to /output/entry.txt, deterministically: the same
constant text on every run, no clock, no randomness, no network.
"""

import os

REVIEW = (
    "The hotel bed folds itself into the wall at midnight, the shower boils "
    "me alive whenever a neighbour flushes, and the locals call this "
    "hospitality. "
    "One star \u2014 I have slept in asteroid craters with better plumbing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
