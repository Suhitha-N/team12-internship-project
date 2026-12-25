"""Build the clean_quantities table from raw_pattis.

Keeps only coded identifiers and quantities in kg. Names, mobile numbers
and villages are never copied. Prints counts only, never row values.
"""
from pathlib import Path

import duckdb

from src.transform.units import member_code, to_kg

DB_PATH = Path("data/harvestiq_raw.duckdb")


def main():
    con = duckdb.connect(str(DB_PATH))
    rows = con.execute(
        "SELECT __source_file, TXN_NO, TYPE, PARTY_CODE, QTY, UNIT FROM raw_pattis"
    ).fetchall()

    clean = []
    for source_file, txn_no, row_type, party_code, qty, unit in rows:
        quantity_kg = to_kg(qty, unit)
        flag = "OK" if quantity_kg is not None else "UNKNOWN_UNIT_OR_QUANTITY"
        clean.append(
            (source_file, txn_no, row_type, member_code(party_code), qty, unit, quantity_kg, flag)
        )

    con.execute("DROP TABLE IF EXISTS clean_quantities")
    con.execute(
        """
        CREATE TABLE clean_quantities (
            source_file VARCHAR, txn_no VARCHAR, type VARCHAR, party_code VARCHAR,
            qty_original VARCHAR, unit_original VARCHAR, quantity_kg DOUBLE, unit_flag VARCHAR
        )
        """
    )
    con.executemany("INSERT INTO clean_quantities VALUES (?, ?, ?, ?, ?, ?, ?, ?)", clean)
    flagged = sum(1 for r in clean if r[7] != "OK")
    unidentified = sum(1 for r in clean if r[3] == "UNIDENTIFIED")
    con.close()

    print(f"Rows in clean_quantities: {len(clean)}")
    print(f"Rows flagged (unknown unit or quantity): {flagged}")
    print(f"Rows with no party code (UNIDENTIFIED): {unidentified}")


if __name__ == "__main__":
    main()
