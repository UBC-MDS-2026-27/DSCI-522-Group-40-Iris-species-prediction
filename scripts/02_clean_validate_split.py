"""Clean, validate, and split the Iris dataset into training and test sets."""

import os

import click
import pandas as pd
import pointblank as pb
from sklearn.model_selection import train_test_split


@click.command()
@click.option(
    "--input-path",
    type=str,
    required=True,
    help="Path to the raw Iris dataset.",
)
@click.option(
    "--output-dir",
    type=str,
    required=True,
    help="Directory to save the processed datasets.",
)
@click.option(
    "--test-size",
    type=float,
    default=0.3,
    help="Proportion of data assigned to the test set.",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    help="Random seed for reproducibility.",
)
def main(input_path, output_dir, test_size, seed):
    column_names = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "species",
    ]

    # Check 1: Validate the raw data file format.
    with open(input_path, "r") as f:
        lines = f.read().splitlines()

    # Allow one trailing blank line present in the original UCI dataset.
    if lines and not lines[-1].strip():
        lines.pop()

    for line in lines:
        if len(line.split(",")) != 5 and line.strip():
            raise ValueError(
                "Invalid file format: expected five comma-separated fields."
            )

    iris = pd.read_csv(input_path, header=None, names=column_names)

    # Check 2: Validate column names.
    expected_columns = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "species",
    ]

    if list(iris.columns) != expected_columns:
        raise ValueError("The dataset does not contain the expected column names.")

    # Check 3: Check for empty observations.
    if iris.empty or iris.isna().all(axis=1).any():
        raise ValueError("The dataset contains no data or has empty observations.")

    if any(not line.strip() for line in lines):
        raise ValueError("The dataset contains an empty observation.")

    # Check 4: Validate missingness in all columns.
    validation = (
        pb.Validate(data=iris).col_vals_not_null(columns=column_names).interrogate()
    )

    validation.assert_passing()

    # Check 5: Validate column data types.
    numeric_columns = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
    ]

    for column in numeric_columns:
        if not pd.api.types.is_numeric_dtype(iris[column]):
            raise ValueError(f"{column} must contain numeric values.")

    if not iris["species"].map(lambda value: isinstance(value, str)).all():
        raise ValueError("The species column must contain strings.")

    # Clean the dataset.
    iris = iris.dropna(how="all")
    iris["species"] = iris["species"].str.replace("Iris-", "", regex=False)

    # Check 6: Detect duplicate observations.
    duplicate_count = iris.duplicated().sum()

    if duplicate_count > 0:
        print(
            f"Warning: {duplicate_count} duplicate observations detected. "
            "Duplicates are retained because different flowers may have "
            "identical recorded measurements."
        )

    # Check 7: Validate measurement ranges.
    # Use ranges wider than the observed measurements to detect
    # unusually large, small, or invalid values.
    validation = (
        pb.Validate(data=iris)
        .col_vals_between(columns="sepal_length", left=3, right=10)
        .col_vals_between(columns="sepal_width", left=1, right=6)
        .col_vals_between(columns="petal_length", left=0.5, right=9)
        .col_vals_between(columns="petal_width", left=0.05, right=4)
        .interrogate()
    )

    validation.assert_passing()

    # Check 8: Validate species categories.
    expected_species = {"setosa", "versicolor", "virginica"}

    if set(iris["species"]) != expected_species:
        raise ValueError("The dataset contains incorrect species categories.")

    # Check 9: Validate the expected target distribution.
    # The original Iris dataset contains 50 observations per species.
    species_counts = iris["species"].value_counts()

    if not (species_counts == 50).all():
        raise ValueError("Expected 50 observations for each Iris species.")

    # Create stratified training and test sets.
    train_df, test_df = train_test_split(
        iris,
        test_size=test_size,
        stratify=iris["species"],
        random_state=seed,
    )

    # Check 10: Detect anomalous feature-target correlations.
    # Encode each species as a binary indicator for Pearson correlation.
    # Use training data only to avoid data leakage.
    species_encoded = pd.get_dummies(train_df["species"], dtype=int)

    combined = pd.concat([train_df[numeric_columns], species_encoded], axis=1)

    target_correlations = combined.corr().loc[numeric_columns, species_encoded.columns]

    # A threshold of 0.99 detects nearly perfect correlations
    # without flagging the expected strong correlations in the Iris data.
    if (target_correlations.abs() >= 0.99).any().any():
        raise ValueError("Anomalous feature-target correlation detected.")

    # Check 11: Detect anomalous feature-feature correlations.
    # Calculate correlations using training data only.
    feature_correlations = train_df[numeric_columns].corr()

    # Compare different features, excluding self-correlations.
    for column in numeric_columns:
        for other_column in numeric_columns:
            if column != other_column:
                if abs(feature_correlations.loc[column, other_column]) >= 0.99:
                    raise ValueError(
                        f"Anomalous correlation between "
                        f"{column} and {other_column}."
                    )

    # Save the datasets after all validation checks have passed.
    os.makedirs(output_dir, exist_ok=True)

    iris.to_csv(os.path.join(output_dir, "iris_clean.csv"), index=False)
    train_df.to_csv(os.path.join(output_dir, "iris_train.csv"), index=False)
    test_df.to_csv(os.path.join(output_dir, "iris_test.csv"), index=False)


if __name__ == "__main__":
    main()
