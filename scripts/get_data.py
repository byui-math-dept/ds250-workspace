"""Backup: get a fresh copy of the course data.

The data is already in each unit's folder. Use this only if a file is missing
or won't open:

    uv run python scripts/get_data.py unit3     one unit
    uv run python scripts/get_data.py all       every unit

It replaces that unit's data files with the originals from the course template
on GitHub. It never touches your .qmd files.
"""

import os
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/byui-math-dept/ds250-workspace/main/projects"
PROJECTS = Path(__file__).resolve().parent.parent / "projects"
FILES = {
    "unit1": ["names_year.csv.gz"],
    "unit2": ["flights_missing.json", "mtcars_missing.json"],
    "unit3": ["lahmansbaseballdb.sqlite"],
    "unit4": ["dwellings_ml.csv", "dwellings_neighborhoods_ml.csv", "dwellings_denver.csv"],
    "unit5": ["StarWars_with_emails.csv"],
}


def download(unit: str, name: str) -> None:
    target = PROJECTS / unit / name
    target.parent.mkdir(parents=True, exist_ok=True)
    # Download to a temporary file, then swap it in, so a download that stops
    # early never replaces a good file.
    fd, tmp = tempfile.mkstemp(dir=target.parent, prefix=name, suffix=".part")
    try:
        with os.fdopen(fd, "wb") as out, urllib.request.urlopen(f"{SOURCE}/{unit}/{name}", timeout=60) as resp:
            expected = int(resp.headers.get("Content-Length", 0))
            size = 0
            while chunk := resp.read(1 << 20):
                out.write(chunk)
                size += len(chunk)
        if size == 0 or (expected and size != expected):
            raise OSError(f"the download stopped early ({size} of {expected} bytes)")
        os.chmod(tmp, 0o644)  # mkstemp makes it owner-only
        os.replace(tmp, target)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print(f"Saved projects/{unit}/{name}", flush=True)


def main(args: list[str]) -> int:
    units = list(FILES) if args == ["all"] else args
    if not units or any(u not in FILES for u in units):
        print(f"Say which unit: {', '.join(FILES)}, or all", file=sys.stderr)
        return 2
    failed = False
    for unit in units:
        for name in FILES[unit]:
            try:
                try:
                    download(unit, name)
                except OSError:  # an empty or broken download often works the second time
                    time.sleep(3)
                    download(unit, name)
            except OSError as e:
                print(f"Couldn't get {name}: {e}\nYour current file was not changed. "
                      "Close anything that has it open, check your internet, and try again.", file=sys.stderr)
                failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
