"""Select the best model from cross-validation results."""

import pandas as pd


def select_best_model(cv_results: pd.DataFrame) -> str:
    """Return the name of the model with the highest mean validation accuracy.

    The results table must contain Model, Mean validation accuracy,
    and SD validation accuracy columns. Use the unrounded mean scores.
    If the highest means are exactly equal, prefer the model with the
    lower standard deviation. If both scores match, keep the first model.

    Raises:
        ValueError: If the results table is empty.
    """
    if cv_results.empty:
        raise ValueError("Cannot select a model from an empty results table.")

    mean_accuracy = cv_results["Mean validation accuracy"]
    top_models = cv_results.loc[mean_accuracy == mean_accuracy.max()]

    validation_sd = top_models["SD validation accuracy"]
    return top_models.loc[validation_sd == validation_sd.min(), "Model"].iloc[0]
