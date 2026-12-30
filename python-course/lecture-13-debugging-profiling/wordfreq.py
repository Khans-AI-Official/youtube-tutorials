"""The 10 most common words in five books. Same answer, two fixes."""
import time
from pathlib import Path

PUNCTUATION = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~“”‘’—"
DELETE_PUNCTUATION = str.maketrans("", "", PUNCTUATION)
STOP_WORDS = set(Path("stop_words.txt").read_text(encoding="utf-8").split())


def strip_gutenberg(text):
    """Keep only the book, between the START and END markers."""
    start = text.index("\n", text.index("*** START OF")) + 1
    end = text.index("*** END OF")
    return text[start:end]


def clean_word(word):
    return word.lower().translate(DELETE_PUNCTUATION)


def count_words(text):
    counts = {}
    for raw in text.split():
        word = clean_word(raw)
        if word and word not in STOP_WORDS:
            counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts, n=10):
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]


def main():
    start = time.perf_counter()
    total = {}
    for path in sorted(Path("books").glob("*.txt")):
        text = strip_gutenberg(path.read_text(encoding="utf-8"))
        counts = count_words(text)
        for word, n in counts.items():
            total[word] = total.get(word, 0) + n
        print(f"{path.stem:<20} {sum(counts.values()):>7,} words kept")
    for word, n in top_words(total):
        print(f"  {word:<10} {n:>6,}")
    print(f"took {time.perf_counter() - start:.2f} s")


if __name__ == "__main__":
    main()
