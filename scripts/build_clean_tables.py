from pathlib import Path
import sys
import duckdb

DB_PATH = Path("data/harvestiq.duckdb")
SQL_DIR = Path("sql")


def main() -> int:
    sql_files = sorted(SQL_DIR.glob("*.sql"))
    if not sql_files:
        print("No .sql files found in sql/", file=sys.stderr)
        return 1

    con = duckdb.connect(str(DB_PATH))
    try:
        for path in sql_files:
            query = path.read_text(encoding="utf-8").strip()
            if not query:
                continue
            print(f"Running {path}...")
            con.execute(query)
    finally:
        con.close()

    print("Clean tables built successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
