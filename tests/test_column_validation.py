"""Tests for schema validation of the headerless Iris dataset."""

import runpy
from pathlib import Path

import pytest
from click.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]

main = runpy.run_path(str(ROOT / "scripts/02_clean_validate_split.py"))["main"]


@pytest.mark.parametrize(
    "content",
    [
        "5.1,3.5,1.4,Iris-setosa\n",
        "5.1,3.5,1.4,0.2,Iris-setosa,extra\n",
    ],
    ids=["too_few_columns", "too_many_columns"],
)
def test_invalid_column_count(tmp_path, content):
    """Verify that files with invalid column counts are rejected."""
    input_path = tmp_path / "iris.data"
    input_path.write_text(content)

    result = CliRunner().invoke(
        main,
        [
            "--input-path",
            str(input_path),
            "--output-dir",
            str(tmp_path / "output"),
        ],
    )

    assert result.exit_code != 0
    assert isinstance(result.exception, ValueError)
    assert "expected five comma-separated fields" in str(result.exception)


def test_parsed_column_count(tmp_path):
    """Reject input that parses into fewer than five columns."""
    input_path = tmp_path / "iris.data"
    input_path.write_text('"5.1,3.5",1.4,0.2,Iris-setosa\n')

    result = CliRunner().invoke(
        main,
        [
            "--input-path",
            str(input_path),
            "--output-dir",
            str(tmp_path / "output"),
        ],
    )

    assert result.exit_code != 0
    assert isinstance(result.exception, ValueError)
    assert "expected five columns" in str(result.exception)
