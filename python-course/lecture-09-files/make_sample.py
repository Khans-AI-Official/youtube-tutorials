"""Create a messy sample downloads folder: 40 mixed files with real dates."""
import os
import random
import zipfile
import zlib
import struct
from datetime import datetime
from pathlib import Path

random.seed(9)
FOLDER = Path("downloads")

NAMES = [
    "IMG_2041.jpg", "IMG_2042.jpg", "IMG_2107.jpg", "screenshot_0912.png",
    "screenshot_1104.png", "logo_final.png", "logo_final_v2.png", "banner.gif",
    "invoice_oct.pdf", "invoice_nov.pdf", "invoice_dec.pdf", "lecture_notes.pdf",
    "cv_bilal.docx", "offer_letter.docx", "notes.txt", "todo.md", "readme.txt",
    "census_sample.csv", "prices_2026.csv", "results.json", "config_backup.json",
    "budget.xlsx", "photos_trip.zip", "project_backup.zip", "fonts.zip",
    "podcast_ep12.mp3", "voice_note.wav", "intro_clip.mp4", "screen_recording.mp4",
    "train.py", "plot_ages.py", "setup_tool.exe", "driver_installer.msi",
    "data_dump.sql", "old_page.html", "map.kml", "slides_week3.pptx",
    "report_draft.docx", "IMG_2210.JPG", "unknown_file",
]


def png_bytes():
    """A real 8x8 PNG image."""
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    raw = b"".join(b"\x00" + bytes(random.randrange(256) for _ in range(24)) for _ in range(8))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def content(name):
    suffix = Path(name).suffix.lower()
    if suffix in (".png", ".jpg", ".gif"):
        return png_bytes()          # same bytes for every image type: fine for sorting
    if suffix == ".csv":
        return b"age,occupation\n39,Adm-clerical\n50,Exec-managerial\n"
    if suffix == ".json":
        return b'{"ok": true}\n'
    if suffix in (".txt", ".md", ".py", ".sql", ".html", ".kml"):
        return f"sample file: {name}\n".encode("utf-8")
    return bytes(random.randrange(256) for _ in range(random.randint(200, 4000)))


FOLDER.mkdir(exist_ok=True)
for name in NAMES:
    path = FOLDER / name
    if path.suffix == ".zip":
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("inside.txt", "sample archive\n")
    else:
        path.write_bytes(content(name))
    month = random.choice([10, 11, 12])
    for tag, m in (("_oct", 10), ("_nov", 11), ("_dec", 12)):
        if tag in name:
            month = m
    day = random.randint(1, 28)
    when = datetime(2026, month, day, random.randint(8, 22), random.randint(0, 59)).timestamp()
    os.utime(path, (when, when))

print(f"created {FOLDER}/ with {len(NAMES)} files")
