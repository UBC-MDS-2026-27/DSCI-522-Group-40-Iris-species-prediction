"""Tests for the validate_class_counts function."""

import pandas as pd
import pytest

from src.validate_class_counts import validate_class_counts


# Normal case 1: original Iris class counts
def test_default_class_counts():
    iris = pd.DataFrame(
        {"species": ["setosa"] * 50 + ["versicolor"] * 50 + ["virginica"] * 50}
    )

    assert validate_class_counts(iris) is None


# Normal case 2: configurable class counts
def test_custom_class_counts():
    iris = pd.DataFrame(
        {"species": ["setosa"] * 20 + ["versicolor"] * 20 + ["virginica"] * 20}
    )

    assert validate_class_counts(iris, expected_count=20) is None


# Edge case: one observation per species
def test_minimum_class_counts():
    iris = pd.DataFrame({"species": ["setosa", "versicolor", "virginica"]})

    assert validate_class_counts(iris, expected_count=1) is None


# Error case 1: incorrect class counts
def test_incorrect_class_counts():
    iris = pd.DataFrame({"species": ["setosa", "setosa", "versicolor", "virginica"]})

    with pytest.raises(ValueError, match="Expected 1 observations"):
        validate_class_counts(iris, expected_count=1)


# Error case 2: missing species
def test_missing_species():
    iris = pd.DataFrame({"species": ["setosa", "versicolor"]})

    with pytest.raises(ValueError, match="incorrect species categories"):
        validate_class_counts(iris, expected_count=1)


# Error case 3: invalid expected count
def test_invalid_expected_count():
    iris = pd.DataFrame({"species": ["setosa", "versicolor", "virginica"]})

    with pytest.raises(ValueError, match="positive integer"):
        validate_class_counts(iris, expected_count=0)
