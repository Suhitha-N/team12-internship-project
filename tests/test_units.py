from src.transform.units import member_code, to_kg


def test_kg_is_unchanged():
    assert to_kg(100, "Kg") == 100


def test_box_is_24_kg():
    assert to_kg(2, "Boxes") == 48


def test_crate_is_20_kg():
    assert to_kg(3, "Crates") == 60


def test_unit_ignores_case_and_spaces():
    assert to_kg(1, " boxes ") == 24


def test_unknown_unit_returns_none():
    assert to_kg(5, "bag") is None


def test_blank_unit_returns_none():
    assert to_kg(5, "") is None


def test_bad_quantity_returns_none():
    assert to_kg("abc", "Kg") is None
    assert to_kg(0, "Kg") is None


def test_member_code_is_kept():
    assert member_code("F001") == "F001"
    assert member_code("  F001 ") == "F001"


def test_blank_member_code_is_unidentified():
    assert member_code("") == "UNIDENTIFIED"
    assert member_code(None) == "UNIDENTIFIED"
