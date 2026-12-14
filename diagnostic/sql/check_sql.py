"""Check your diagnostic SQL answers without seeing them.

    py diagnostic/sql/check_sql.py        check all five
    py diagnostic/sql/check_sql.py q3     check one

Run build_db.py first.
Column names don't matter; column order and row order do.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "people_diag.db"
EXPECTED = {
    "q1": {
        "rows": 5,
        "cols": 3,
        "hash": "9ea40743f40df730"
    },
    "q2": {
        "rows": 11,
        "cols": 5,
        "hash": "75c3347e73fe3cbc"
    },
    "q3": {
        "rows": 9,
        "cols": 3,
        "hash": "baae6a512cee06af"
    },
    "q4": {
        "rows": 1,
        "cols": 2,
        "hash": "2753c0ddc2267afe"
    },
    "q5": {
        "rows": 6,
        "cols": 4,
        "hash": "38980c782a83348e"
    }
}


def fingerprint(rows) -> str:
    norm = [[round(float(v), 2) if isinstance(v, (int, float)) and not isinstance(v, bool) else v for v in r]
            for r in rows]
    return hashlib.sha256(json.dumps(norm).encode()).hexdigest()[:16]


def check(name: str, conn: sqlite3.Connection) -> bool:
    text = (HERE / f"{name}.sql").read_text(encoding="utf-8")
    body = "\n".join(line for line in text.splitlines() if not line.strip().startswith("--")).strip()
    if not body:
        print(f"{name}: not started")
        return False
    if "____" in body:
        print(f"{name}: still has blanks (____) to fill in")
        return False
    try:
        rows = conn.execute(body).fetchall()
    except sqlite3.Error as exc:
        print(f"{name}: SQL error: {exc}")
        return False
    want = EXPECTED[name]
    if rows and len(rows[0]) != want["cols"]:
        print(f"{name}: {len(rows[0])} columns, expected {want['cols']}")
        return False
    if len(rows) != want["rows"]:
        print(f"{name}: {len(rows)} rows, expected {want['rows']}")
        return False
    if fingerprint(rows) != want["hash"]:
        print(f"{name}: right shape, wrong values or order. First row: {rows[0]}")
        return False
    print(f"{name}: correct")
    return True


def main() -> None:
    if not DB.exists():
        sys.exit("Run  py diagnostic/sql/build_db.py  first.")
    names = sys.argv[1:] or list(EXPECTED)
    conn = sqlite3.connect(DB)
    score = sum(check(n, conn) for n in names)
    print(f"\n{score}/{len(names)} correct")


if __name__ == "__main__":
    main()
