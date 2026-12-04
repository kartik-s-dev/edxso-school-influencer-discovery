from __future__ import annotations

import pandas as pd


def sanitise_csv_value(value):
    """Neutralise spreadsheet formulas in untrusted CSV text cells."""
    if not isinstance(value, str):
        return value

    # Ignore leading whitespace/control characters when detecting formulas.
    probe = value.lstrip(" \\t\\r\\n\\v\\f")
    if probe.startswith(("=", "+", "-", "@")):
        return "'" + value

    return value


def sanitise_csv_dataframe(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a safe copy; never mutate the original export/display data."""
    safe = frame.copy()
    for column in safe.columns:
        safe[column] = safe[column].map(sanitise_csv_value)
    return safe
