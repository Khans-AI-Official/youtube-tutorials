"""How long is each chapter of a book, in words?"""
import re
import sys
from pathlib import Path

from wordfreq import strip_gutenberg


def chapter_lengths(text):
    pieces = re.split(r"^Chapter \d+\s*$", text, flags=re.MULTILINE)
    lengths = []
    for piece in pieces[1:]:
        words = piece.split()
        lengths.append(len(words))
    return lengths


def main(path):
    text = strip_gutenberg(Path(path).read_text(encoding="utf-8"))
    lengths = chapter_lengths(text)
    if not lengths:
        sys.exit(f"{path}: no 'Chapter N' headings found")
    print(f"{len(lengths)} chapters")
    print(f"words per chapter: shortest {min(lengths):,}, longest {max(lengths):,}")


if __name__ == "__main__":
    main(sys.argv[1])
