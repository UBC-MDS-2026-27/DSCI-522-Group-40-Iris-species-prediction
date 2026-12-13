"""Tests for selecting a model from cross-validation results."""

import pandas as pd
import pytest

from src.select_best_model import select_best_model


def make_results(rows):
    return pd.DataFrame(
        rows,
        columns=["Model", "Mean validation accuracy", "SD validation accuracy"],
    )


def test_selects_model_with_higher_mean_accuracy():
    results = make_results([("KNN", 0.91, 0.02), ("Logistic", 0.95, 0.04)])

    assert select_best_model(results) == "Logistic"


def test_compares_unrounded_scores():
    results = make_results(
        [("KNN", 0.94331, 0.01), ("Logistic", 0.94339, 0.05)]
    )

    assert select_best_model(results) == "Logistic"


def test_exact_tie_favors_lower_standard_deviation():
    results = make_results([("KNN", 0.95, 0.05), ("Logistic", 0.95, 0.02)])

    assert select_best_model(results) == "Logistic"


def test_empty_results_raise_value_error():
    with pytest.raises(ValueError):
        select_best_model(make_results([]))
