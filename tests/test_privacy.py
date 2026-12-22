import csv
import re
from pathlib import Path

import duckdb
import pytest

RAW_DIR = Path("data/raw")
LOG_DIR = Path("logs")
DB_PATH = Path("data/harvestiq_raw.duckdb")
FORBIDDEN_COLUMNS = {"party_name", "mobile", "village"}
# An isolated 10-digit number; checksums (hex text) are not matched.
PHONE = re.compile(r"(?<![0-9A-Za-z])\d{10}(?![0-9A-Za-z])")


def _personal_values():
    """Names, mobiles and villages of farmer rows, read from the local raw files."""
    values = set()
    for path in sorted(RAW_DIR.glob("KHAGS_pattis_*.csv")):
        with path.open(newline="", encoding="utf-8", errors="replace") as handle:
            for row in csv.DictReader(handle):
                if row.get("TYPE") in ("Purchase", "Collection"):
                    for column in ("PARTY_NAME", "MOBILE", "VILLAGE"):
                        value = (row.get(column) or "").strip()
                        if len(value) >= 4:
                            values.add(value)
    return values


def test_logs_have_no_personal_data():
    values = _personal_values()
    if not values:
        pytest.skip("raw files are not on this machine")
    for log_file in LOG_DIR.glob("*"):
        text = log_file.read_text(encoding="utf-8", errors="replace")
        has_phone = PHONE.search(text) is not None
        has_value = any(value in text for value in values)
        # The messages never include the value itself, so a failure cannot leak it.
        assert not has_phone, f"phone-like number found in {log_file.name}"
        assert not has_value, f"personal value found in {log_file.name}"


def test_clean_table_has_no_personal_data():
    values = _personal_values()
    if not values or not DB_PATH.exists():
        pytest.skip("raw files or database are not on this machine")
    con = duckdb.connect(str(DB_PATH), read_only=True)
    columns = {r[0].lower() for r in con.execute("DESCRIBE clean_quantities").fetchall()}
    has_forbidden_column = bool(columns & FORBIDDEN_COLUMNS)
    cells = con.execute("SELECT * FROM clean_quantities").fetchall()
    con.close()
    texts = ["" if cell is None else str(cell) for row in cells for cell in row]
    has_phone = any(PHONE.search(text) is not None for text in texts)
    has_value = any(text in values for text in texts)
    assert not has_forbidden_column, "clean_quantities has a personal-data column"
    assert not has_phone, "phone-like number found in clean_quantities"
    assert not has_value, "personal value found in clean_quantities"
