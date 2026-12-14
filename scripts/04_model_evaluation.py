"""Train and evaluate classifiers on the Iris dataset."""
import json
import sys
from pathlib import Path

import click
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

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

    param_grids = {
        "Dummy (most frequent)": {},
        "k-nearest neighbours": {
            "kneighborsclassifier__n_neighbors": [3, 5, 7, 9, 11],
            "kneighborsclassifier__weights": ["uniform", "distance"],
        },
        "Logistic regression": {
            "logisticregression__C": [0.01, 0.1, 1, 10, 100],
        },
    }

    cv_rows = []
    best_params_by_model = {}

    for name, model in models.items():
        search = GridSearchCV(
            model,
            param_grids[name],
            cv=5,
            scoring="accuracy",
            return_train_score=True,
            refit=False,
        )
        search.fit(X_train, y_train)
        best_params_by_model[name] = search.best_params_
        scores = search.cv_results_
        best_index = search.best_index_

        cv_rows.append(
            {
                "Model": name,
                "Mean train accuracy": scores["mean_train_score"][best_index],
                "Mean validation accuracy": search.best_score_,
                "SD validation accuracy": scores["std_test_score"][best_index],
                "Selected hyperparameters": json.dumps(
                    search.best_params_, sort_keys=True
                ),
            }
        )

    cv_results = pd.DataFrame(cv_rows)

    best_model_name = select_best_model(cv_results)

    final_model = models[best_model_name].set_params(
        **best_params_by_model[best_model_name]
    )
    final_model.fit(X_train, y_train)
    predictions = final_model.predict(X_test)
    # Sensitivity analysis: exclude test observations whose
    # measurements exactly match a training observation.
    train_measurements = set(
        X_train.itertuples(index=False, name=None)
    )
    overlap_mask = X_test.apply(
        lambda row: tuple(row) in train_measurements, axis=1
    )

    filtered_test_size = int((~overlap_mask).sum())

    original_accuracy = accuracy_score(y_test, predictions)

    filtered_accuracy = (
        accuracy_score(
            y_test.loc[~overlap_mask],
            predictions[(~overlap_mask).to_numpy()],
        )
        if filtered_test_size > 0
        else float("nan")
    )

    sensitivity_results = pd.DataFrame(
        [{
            "Model": best_model_name,
            "Original test size": len(X_test),
            "Overlapping observations": int(overlap_mask.sum()),
            "Filtered test size": filtered_test_size,
            "Original accuracy": original_accuracy,
            "Filtered accuracy": filtered_accuracy,
            "Accuracy difference (percentage points)": (
                filtered_accuracy - original_accuracy
            ) * 100,
        }]
    )

    species = final_model.classes_
    precision, recall, f1, support = precision_recall_fscore_support(
        y_test, predictions, labels=species, zero_division=0
    )
    species_metrics = pd.DataFrame(
        {
            "Species": species,
            "Precision": precision,
            "Recall": recall,
            "F1-score": f1,
            "Support": support,
        }
    )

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
    species_metrics.to_csv(output_dir / "species_metrics.csv", index=False)
    sensitivity_results.to_csv(
        output_dir / "sensitivity_analysis.csv", index=False
    )


if __name__ == "__main__":
    main()
