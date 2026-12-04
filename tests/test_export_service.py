import pandas as pd

from services.export_service import sanitise_csv_dataframe


def test_sanitises_formula_prefixes():
    frame = pd.DataFrame({
        "name": ["=1+1", "+SUM(A1:A2)", "-1+2", "@SUM(A1)", "Normal Name"]
    })

    result = sanitise_csv_dataframe(frame)

    assert result["name"].tolist() == [
        "'=1+1",
        "'+SUM(A1:A2)",
        "'-1+2",
        "'@SUM(A1)",
        "Normal Name",
    ]


def test_sanitises_formula_after_leading_whitespace():
    frame = pd.DataFrame({"name": ["  =1+1", "\\t@SUM(A1)"]})

    result = sanitise_csv_dataframe(frame)

    assert result["name"].tolist() == ["'  =1+1", "'\\t@SUM(A1)"]


def test_does_not_mutate_original_dataframe():
    frame = pd.DataFrame({"name": ["=1+1"]})

    sanitise_csv_dataframe(frame)

    assert frame.iloc[0, 0] == "=1+1"


def test_preserves_non_string_values():
    frame = pd.DataFrame({"score": [12.5, None]})

    result = sanitise_csv_dataframe(frame)

    assert result.iloc[0, 0] == 12.5
