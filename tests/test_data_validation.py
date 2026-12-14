"""Tests for data validation and stratified splitting."""

import runpy
from pathlib import Path

import pandas as pd
import pytest
from click.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
main = runpy.run_path(
    str(ROOT / "scripts/02_clean_validate_split.py")
)["main"]


@pytest.fixture
def iris_data():
    """Load the original Iris test fixture."""
    return (ROOT / "tests/fixtures/iris.data").read_text().rstrip() + "\n"


def run_cleaning(tmp_path, content):
    """Run the cleaning script on a temporary dataset."""
    input_path = tmp_path / "iris.data"
    input_path.write_text(content)

    return CliRunner().invoke(
        main,
        [
            "--input-path",
            str(input_path),
            "--output-dir",
            str(tmp_path / "output"),
            "--test-size",
            "0.3",
            "--seed",
            "522",
        ],
    )


def test_missing_measurement(tmp_path, iris_data):
    """Reject observations containing missing measurements."""
    lines = iris_data.splitlines()
    fields = lines[0].split(",")
    fields[0] = ""
    lines[0] = ",".join(fields)

    result = run_cleaning(
        tmp_path, "\n".join(lines) + "\n"
    )

    assert result.exit_code != 0
    assert isinstance(result.exception, AssertionError)


def test_unexpected_species(tmp_path, iris_data):
    """Reject unexpected species categories."""
    content = iris_data.replace(
        "Iris-setosa", "Iris-unknown", 1
    )

    result = run_cleaning(tmp_path, content)

    assert result.exit_code != 0
    assert isinstance(result.exception, ValueError)
    assert "incorrect species categories" in str(result.exception)


def test_stratified_split(tmp_path, iris_data):
    """Verify dataset sizes and class distributions."""
    result = run_cleaning(tmp_path, iris_data)

    assert result.exit_code == 0, result.exception

    train = pd.read_csv(
        tmp_path / "output/iris_train.csv"
    )
    test = pd.read_csv(
        tmp_path / "output/iris_test.csv"
    )

    assert len(train) == 105
    assert len(test) == 45

    assert train["species"].value_counts().to_dict() == {
        "setosa": 35,
        "versicolor": 35,
        "virginica": 35,
    }

    assert test["species"].value_counts().to_dict() == {
        "setosa": 15,
        "versicolor": 15,
        "virginica": 15,
    }
