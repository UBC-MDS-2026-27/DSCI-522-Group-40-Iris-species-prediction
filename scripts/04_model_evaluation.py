"""Train and evaluate classifiers on the Iris dataset."""

import sys
from pathlib import Path

import click
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_validate
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# Allow this script to import from src when run directly.
sys.path.append(str(Path(__file__).resolve().parents[1]))
from src.select_best_model import select_best_model


@click.command()
@click.option(
    "--train-path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the training CSV.",
)
@click.option(
    "--test-path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the test CSV.",
)
@click.option(
    "--output-dir",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Directory for the model evaluation CSVs.",
)
@click.option("--seed", type=int, default=522, show_default=True, help="Random seed.")
def main(train_path, test_path, output_dir, seed):
    train = pd.read_csv(train_path)
    test = pd.read_csv(test_path)

    X_train = train.drop(columns="species")
    y_train = train["species"]
    X_test = test.drop(columns="species")
    y_test = test["species"]

    models = {
        "Dummy (most frequent)": DummyClassifier(strategy="most_frequent"),
        "k-nearest neighbours": make_pipeline(StandardScaler(), KNeighborsClassifier()),
        "Logistic regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=1000, random_state=seed)
        ),
    }

    cv_rows = []
    for name, model in models.items():
        scores = cross_validate(model, X_train, y_train, cv=5, return_train_score=True)
        cv_rows.append(
            {
                "Model": name,
                "Mean train accuracy": scores["train_score"].mean(),
                "Mean validation accuracy": scores["test_score"].mean(),
                "SD validation accuracy": scores["test_score"].std(),
            }
        )

    cv_results = pd.DataFrame(cv_rows)

    best_model_name = select_best_model(cv_results)

    final_model = models[best_model_name].fit(X_train, y_train)
    predictions = final_model.predict(X_test)

    test_metrics = pd.DataFrame(
        [{"Model": best_model_name, "Accuracy": accuracy_score(y_test, predictions)}]
    )
    confusion = pd.crosstab(
        y_test,
        predictions,
        rownames=["Actual species"],
        colnames=["Predicted species"],
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    cv_results.to_csv(output_dir / "cv_results.csv", index=False)
    test_metrics.to_csv(output_dir / "test_metrics.csv", index=False)
    confusion.to_csv(output_dir / "confusion_matrix.csv")


if __name__ == "__main__":
    main()
