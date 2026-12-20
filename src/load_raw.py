import csv
import hashlib
from pathlib import Path
import duckdb

RAW_DIR = Path("data/raw")
DB_PATH = Path("data/harvestiq_raw.duckdb")
LOG_PATH = Path("logs/load_log.csv")


def get_sha256(file_path: Path) -> str:
    """Compute SHA-256 checksum of a file without modifying it."""
    h = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def count_data_rows(file_path: Path) -> int:
    """Count raw data rows in a CSV file excluding the header row."""
    with file_path.open("r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()
    return max(0, len(lines) - 1) if lines else 0


def main():
    csv_files = sorted(RAW_DIR.glob("KHAGS_pattis_*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No KHAGS_pattis_*.csv files found in {RAW_DIR.resolve()}")

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect(str(DB_PATH))
    con.execute("DROP TABLE IF EXISTS raw_pattis;")

    log_rows = []
    first_file = True

    for csv_file in csv_files:
        checksum_before = get_sha256(csv_file)
        file_row_count = count_data_rows(csv_file)
        set_aside_rows = 0

        try:
            if first_file:
                con.execute(
                    """
                    CREATE TABLE raw_pattis AS
                    SELECT *, ? AS __source_file
                    FROM read_csv_auto(?, all_varchar=true, header=true);
                    """,
                    [csv_file.name, str(csv_file)],
                )
                first_file = False
            else:
                con.execute(
                    """
                    INSERT INTO raw_pattis
                    SELECT *, ? AS __source_file
                    FROM read_csv_auto(?, all_varchar=true, header=true);
                    """,
                    [csv_file.name, str(csv_file)],
                )

            loaded_rows = con.execute(
                "SELECT COUNT(*) FROM raw_pattis WHERE __source_file = ?;",
                [csv_file.name],
            ).fetchone()[0]
        except Exception as exc:
            print(f"[ERROR] Failed to load {csv_file.name}: {exc}")
            loaded_rows = 0
            set_aside_rows = file_row_count

        checksum_after = get_sha256(csv_file)
        difference = file_row_count - (loaded_rows + set_aside_rows)

        log_rows.append(
            {
                "file_name": csv_file.name,
                "file_row_count": file_row_count,
                "loaded_rows": loaded_rows,
                "set_aside_rows": set_aside_rows,
                "difference": difference,
                "checksum_before": checksum_before,
                "checksum_after": checksum_after,
                "checksum_match": checksum_before == checksum_after,
            }
        )

    con.close()

    with LOG_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "file_name",
                "file_row_count",
                "loaded_rows",
                "set_aside_rows",
                "difference",
                "checksum_before",
                "checksum_after",
                "checksum_match",
            ],
        )
        writer.writeheader()
        writer.writerows(log_rows)

    total_files = len(log_rows)
    total_loaded = sum(r["loaded_rows"] for r in log_rows)
    total_diff = sum(r["difference"] for r in log_rows)
    all_match = all(r["checksum_match"] for r in log_rows)

    print(f"Processed {total_files} files.")
    print(f"Total loaded rows: {total_loaded}")
    print(f"Total difference: {total_diff}")
    print(f"All checksums match: {all_match}")
    print(f"Load log saved to: {LOG_PATH}")


if __name__ == "__main__":
    main()