"""Build the course data:  py -m people_data

Writes CSV extracts to data/raw/ and a SQLite database to data/people.db
(both at the repo root, both ignored by Git). Takes about 20 seconds.
Rerunning rebuilds everything from scratch; the seed makes it identical.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import sqlite3
import time
from pathlib import Path

from .data import AS_OF, build_dataset

ROOT = Path(__file__).resolve().parents[1]
TABLES = ["workers", "job_history", "compensation", "pay_ranges", "performance", "requisitions",
          "applications", "survey_responses", "survey_population", "headcount_plan"]


def write_csvs(data: dict, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for name in TABLES:
        rows = data[name]
        with open(out / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def write_sqlite(data: dict, db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db_path.unlink(missing_ok=True)
    conn = sqlite3.connect(db_path)
    for name in TABLES:
        rows = data[name]
        cols = list(rows[0])
        conn.execute(f"CREATE TABLE {name} ({', '.join(cols)})")
        conn.executemany(f"INSERT INTO {name} VALUES ({', '.join('?' for _ in cols)})",
                         [[(None if v == "" else v) for v in r.values()] for r in rows])
    conn.execute("CREATE TABLE meta (key TEXT, value TEXT)")
    conn.execute("INSERT INTO meta VALUES ('as_of', ?)", (AS_OF.isoformat(),))
    conn.commit()
    conn.close()


def fingerprint(raw: Path) -> str:
    """Short hash of the job history extract, so you can confirm your build matches the course's."""
    text = (raw / "job_history.csv").read_text(encoding="utf-8").replace("\r\n", "\n")
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(prog="people_data")
    parser.add_argument("--out", default=str(ROOT / "data"), help="output folder (default: data/ at the repo root)")
    args = parser.parse_args(argv)
    started = time.perf_counter()
    data = build_dataset()
    out = Path(args.out)
    write_csvs(data, out / "raw")
    write_sqlite(data, out / "people.db")
    print(f"As of {AS_OF}. Wrote {out / 'raw'} and {out / 'people.db'} in {time.perf_counter() - started:.1f}s")
    print(f"Data fingerprint: {fingerprint(out / 'raw')}  (should match the one in Lesson 1)")
    for name in TABLES:
        print(f"  {name:18} {len(data[name]):>7,} rows")


if __name__ == "__main__":
    main()
