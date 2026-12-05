
"""Clean the Iris dataset and split it into training and test sets."""

import os

import click
import pandas as pd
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

    iris = pd.read_csv(input_path, header=None, names=column_names)

    iris = iris.dropna(how="all")
    iris["species"] = iris["species"].str.replace("Iris-", "", regex=False)

    os.makedirs(output_dir, exist_ok=True)

    iris.to_csv(os.path.join(output_dir, "iris_clean.csv"), index=False)

    train_df, test_df = train_test_split(
        iris,
        test_size=test_size,
        stratify=iris["species"],
        random_state=seed,
    )

    train_df.to_csv(os.path.join(output_dir, "iris_train.csv"), index=False)
    test_df.to_csv(os.path.join(output_dir, "iris_test.csv"), index=False)


if __name__ == "__main__":
    main()
