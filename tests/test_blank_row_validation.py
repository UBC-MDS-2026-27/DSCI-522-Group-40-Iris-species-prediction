"""Tests for blank-row validation in the Iris cleaning script."""

import runpy
from pathlib import Path

import pytest
from click.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
main = runpy.run_path(str(ROOT / "scripts/02_clean_validate_split.py"))["main"]


@pytest.fixture
def iris_data():
    """Load the test fixture without trailing blank rows."""
    return (ROOT / "tests/fixtures/iris.data").read_text().rstrip() + "\n"


@pytest.mark.parametrize(
    "case, should_pass",
    [
        ("no_blank", True),
        ("one_trailing", True),
        ("leading", False),
        ("internal", False),
        ("multiple_trailing", False),
        ("empty", False),
    ],
)
def test_blank_row_validation(tmp_path, iris_data, case, should_pass):
    """Check that valid files pass and invalid blank rows are rejected."""
    datasets = {
        "no_blank": iris_data,
        "one_trailing": iris_data + "\n",
        "leading": "\n" + iris_data,
        "internal": iris_data.replace("\n", "\n\n", 1),
        "multiple_trailing": iris_data + "\n\n",
        "empty": "",
    }

    input_path = tmp_path / "iris.data"
    input_path.write_text(datasets[case])

    result = CliRunner().invoke(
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

    if should_pass:
        assert result.exit_code == 0, result.exception
        assert (tmp_path / "output/iris_clean.csv").exists()
    else:
        assert result.exit_code != 0
        assert isinstance(result.exception, ValueError)

        if case == "empty":
            assert "no data" in str(result.exception)
        else:
            assert "empty observation" in str(result.exception)
