"""Sort a downloads folder into Category/YYYY-MM/ and write a JSON report."""
import json
import os
import shutil
import tomllib
from collections import Counter
from datetime import datetime
from pathlib import Path


def load_config(path):
    with open(path, "rb") as f:            # tomllib needs binary mode
        return tomllib.load(f)


def category_for(path, categories):
    suffix = path.suffix.lower()           # .JPG and .jpg are the same type
    for name, suffixes in categories.items():
        if suffix in suffixes:
            return name
    return "Other"


def free_name(target):
    """notes.txt is taken? Use notes (1).txt, then notes (2).txt ..."""
    candidate, n = target, 1
    while candidate.exists():
        candidate = target.with_stem(f"{target.stem} ({n})")
        n += 1
    return candidate


def organise(source, categories, dry_run):
    moves = []
    for path in sorted(source.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        month = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m")
        target = free_name(source / category_for(path, categories) / month / path.name)
        moves.append({"file": path.name,
                      "to": target.relative_to(source).as_posix(),
                      "bytes": path.stat().st_size})
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(path, target)
    return moves


def main():
    config = load_config("config.toml")
    source = Path(config["organiser"]["source"])
    dry_run = os.environ.get("ORGANISER_DRY_RUN", "0") == "1"
    moves = organise(source, config["categories"], dry_run)

    report = {"run_at": datetime.now().isoformat(timespec="seconds"),
              "dry_run": dry_run, "moved": len(moves), "files": moves}
    report_path = Path(config["organiser"]["report"])
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    counts = Counter(m["to"].split("/")[0] for m in moves)
    for category, n in counts.most_common():
        print(f"{category:<11} {n:>3}")
    verb = "would move" if dry_run else "moved"
    noun = "file" if len(moves) == 1 else "files"
    print(f"{len(moves)} {noun} {verb}, report: {report_path}")


if __name__ == "__main__":
    main()
