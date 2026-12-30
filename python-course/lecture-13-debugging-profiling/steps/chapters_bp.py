"""How long is each chapter of a book, in words?"""
import sys
from pathlib import Path

from wordfreq import strip_gutenberg


def chapter_lengths(text):
    pieces = text.split("Chapter")
    lengths = []
    for piece in pieces[1:]:
        words = piece.split()
        if len(words) < 50:
            breakpoint()
        lengths.append(len(words))
    return lengths


def main(path):
    text = strip_gutenberg(Path(path).read_text(encoding="utf-8"))
    lengths = chapter_lengths(text)
    print(f"{len(lengths)} chapters")
    print(f"words per chapter: shortest {min(lengths):,}, longest {max(lengths):,}")


if __name__ == "__main__":
    main(sys.argv[1])
