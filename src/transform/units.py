KG_PER_UNIT = {"kg": 1, "box": 24, "boxes": 24, "crate": 20, "crates": 20}


def to_kg(qty, unit):
    """Return the quantity in kg, or None if the unit or quantity is invalid.

    A row that returns None is flagged by the caller, never guessed.
    """
    factor = KG_PER_UNIT.get(str(unit).strip().lower())
    try:
        quantity = float(qty)
    except (TypeError, ValueError):
        return None
    if factor is None or not quantity > 0:
        return None
    return quantity * factor


def member_code(party_code):
    """Return the farmer code, or 'UNIDENTIFIED' when there is none."""
    code = "" if party_code is None else str(party_code).strip()
    if code.lower() in ("", "nan", "none"):
        return "UNIDENTIFIED"
    return code
