"""Build the SQL diagnostic database.   py diagnostic/sql/build_db.py   (from the repo folder)

Creates diagnostic/sql/people_diag.db from the course's synthetic data, with a few
ready-made tables so the questions test SQL, not HR data cleaning (that's Lesson 4 onward).
Safe to rerun.
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

from people_data import AS_OF, build_dataset  # noqa: E402

DB = HERE / "people_diag.db"
LEGACY = {"Pt Support": "Patient Support", "Data and Analytics": "Data & Analytics", "Ad sales": "Ad Sales"}


def main() -> None:
    d = build_dataset()
    DB.unlink(missing_ok=True)
    conn = sqlite3.connect(DB)
    rows, seen = [], set()
    for r in d["job_history"]:
        key = tuple(v for k, v in r.items() if k != "row_id")
        if key in seen:
            continue
        seen.add(key)
        dept = r["department"].strip()
        rows.append({**r, "department": LEGACY.get(dept, dept), "manager_id": r["manager_id"] or None})
    cols = list(rows[0])
    conn.execute(f"CREATE TABLE job_history ({', '.join(cols)})")
    conn.executemany(f"INSERT INTO job_history VALUES ({', '.join('?' * len(cols))})", [list(r.values()) for r in rows])
    conn.executescript(f"""
        CREATE TABLE employees_current AS
        WITH ranked AS (
            SELECT *, ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY effective_date DESC, row_id DESC) AS rn
            FROM job_history WHERE effective_date <= '{AS_OF.isoformat()}')
        SELECT employee_id, business_unit, department, job_family, job_level, location, geo_zone, manager_id, fte
        FROM ranked WHERE rn = 1 AND status = 'Active' AND employee_type = 'Regular';
        CREATE TABLE terminations AS
        SELECT employee_id, date(effective_date, '-1 day') AS last_day, business_unit, department, job_level,
               termination_type, termination_reason, regretted
        FROM job_history
        WHERE action = 'Termination' AND employee_type = 'Regular' AND effective_date <= '{AS_OF.isoformat()}';
    """)
    for name in ("compensation", "applications", "requisitions"):
        table = d[name]
        cols = list(table[0])
        conn.execute(f"CREATE TABLE {name} ({', '.join(cols)})")
        conn.executemany(f"INSERT INTO {name} VALUES ({', '.join('?' * len(cols))})",
                         [[(None if v == "" else v) for v in r.values()] for r in table])
    conn.commit()
    for t in ("employees_current", "terminations", "job_history", "compensation", "applications", "requisitions"):
        print(f"{t:18} {conn.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>7,} rows")
    conn.close()
    print(f"Built {DB}")


if __name__ == "__main__":
    main()
