"""Every unit's data file arrived complete and opens. Run by fresh-copy-check.yml."""

import sqlite3
import sys
from pathlib import Path

import polars as pl

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from get_data import FILES  # noqa: E402

# Rows in each file (for the database, tables). Update these if the data changes.
EXPECTED = {
    "names_year.csv.gz": 640295,
    "flights_missing.json": 924,
    "mtcars_missing.json": 32,
    "lahmansbaseballdb.sqlite": 29,
    "dwellings_ml.csv": 22913,
    "dwellings_neighborhoods_ml.csv": 22913,
    "dwellings_denver.csv": 22913,
    "StarWars_with_emails.csv": 1197,
}


def count(path: Path) -> int:
    if path.suffix == ".sqlite":
        con = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
        assert con.execute("PRAGMA integrity_check").fetchone() == ("ok",), f"{path.name} is damaged"
        return con.execute("SELECT count(*) FROM sqlite_master WHERE type = 'table'").fetchone()[0]
    if path.suffix == ".json":
        return pl.read_json(path).height
    return pl.read_csv(path, encoding="utf8-lossy", infer_schema_length=None, truncate_ragged_lines=True).height


for unit, names in FILES.items():
    for name in names:
        path = ROOT / "projects" / unit / name
        found = count(path)
        print(f"{name}: {path.stat().st_size:,} bytes, {found:,} {'tables' if path.suffix == '.sqlite' else 'rows'}")
        assert found == EXPECTED[name], f"{name}: expected {EXPECTED[name]:,}, found {found:,}"
print("every data file works")
