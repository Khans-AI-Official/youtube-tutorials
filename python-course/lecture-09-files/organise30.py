"""Sort a downloads folder into Category/YYYY-MM/ folders."""
import json
import shutil
from datetime import datetime
from pathlib import Path

TYPES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif"},
    "Documents": {".pdf", ".docx", ".txt", ".md", ".pptx"},
    "Data": {".csv", ".json", ".xlsx", ".sql"},
    "Archives": {".zip"},
    "Media": {".mp3", ".wav", ".mp4"},
}

def category(path):
    for name, suffixes in TYPES.items():
        if path.suffix.lower() in suffixes:
            return name
    return "Other"

source, moves = Path("downloads"), []
for path in sorted(p for p in source.iterdir() if p.is_file()):
    stamp = datetime.fromtimestamp(path.stat().st_mtime)
    target = source / category(path) / f"{stamp:%Y-%m}" / path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(path, target)
    moves.append({"file": path.name, "to": target.as_posix()})

Path("report.json").write_text(json.dumps(moves, indent=2), encoding="utf-8")
print(len(moves), "files moved")
