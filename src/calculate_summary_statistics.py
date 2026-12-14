import pandas as pd


def calculate_summary_statistics(train_df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the mean and standard deviation of measurements by species.

    Parameters
    ----------
    train_df : pd.DataFrame
        Training dataset containing a species column and numeric
        measurement columns.

    Returns
    -------
    pd.DataFrame
        Summary statistics grouped by species, rounded to two decimal
        places, with flattened column names.

    Raises
    ------
    ValueError
        If the input DataFrame is empty.
    KeyError
        If the species column is missing.
    """
    if train_df.empty:
        raise ValueError("The training DataFrame cannot be empty.")

    if "species" not in train_df.columns:
        raise KeyError("The training DataFrame must contain a species column.")

    summary_table = train_df.groupby("species").agg(["mean", "std"]).round(2)

    summary_table.columns = [
        f"{measurement}_{statistic}"
        for measurement, statistic in summary_table.columns
    ]

    return summary_table