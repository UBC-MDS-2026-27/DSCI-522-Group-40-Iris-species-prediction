import pandas as pd
import pytest

from src.calculate_summary_statistics import calculate_summary_statistics


def test_multiple_species():
    df = pd.DataFrame(
        {
            "species": ["setosa", "setosa", "virginica", "virginica"],
            "petal_length": [1.0, 3.0, 4.0, 6.0],
        }
    )

    result = calculate_summary_statistics(df)

    assert result.loc["setosa", "petal_length_mean"] == 2.0
    assert result.loc["virginica", "petal_length_mean"] == 5.0
    assert result.loc["setosa", "petal_length_std"] == 1.41
    assert result.loc["virginica", "petal_length_std"] == 1.41


def test_column_names_and_rounding():
    df = pd.DataFrame(
        {
            "species": ["setosa", "setosa"],
            "petal_length": [1.111, 2.222],
            "petal_width": [0.111, 0.222],
        }
    )

    result = calculate_summary_statistics(df)

    assert list(result.columns) == [
        "petal_length_mean",
        "petal_length_std",
        "petal_width_mean",
        "petal_width_std",
    ]
    assert result.loc["setosa", "petal_length_mean"] == 1.67
    assert result.loc["setosa", "petal_width_mean"] == 0.17


def test_single_observation():
    df = pd.DataFrame({"species": ["setosa"], "petal_length": [1.5]})

    result = calculate_summary_statistics(df)

    assert result.loc["setosa", "petal_length_mean"] == 1.5
    assert pd.isna(result.loc["setosa", "petal_length_std"])


def test_empty_dataframe():
    df = pd.DataFrame(columns=["species", "petal_length"])

    with pytest.raises(ValueError):
        calculate_summary_statistics(df)


def test_missing_species_column():
    df = pd.DataFrame({"petal_length": [1.0, 2.0]})

    with pytest.raises(KeyError):
        calculate_summary_statistics(df)
