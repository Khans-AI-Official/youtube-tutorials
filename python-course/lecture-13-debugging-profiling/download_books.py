"""Download five public-domain books from Project Gutenberg into books/."""
from pathlib import Path

import requests

BOOKS = {
    1342: "pride_and_prejudice",
    2701: "moby_dick",
    84: "frankenstein",
    1661: "sherlock_holmes",
    98: "tale_of_two_cities",
}
URL = "https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt"

out = Path("books")
out.mkdir(exist_ok=True)
for book_id, name in BOOKS.items():
    path = out / f"{name}.txt"
    if path.exists():
        print(f"{path} already here")
        continue
    r = requests.get(URL.format(id=book_id), timeout=30)
    r.raise_for_status()
    path.write_text(r.content.decode("utf-8-sig"), encoding="utf-8")
    print(f"{path}  {path.stat().st_size:,} bytes")
