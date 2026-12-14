# Makefile for the Iris species prediction analysis.
# Run it inside the container, for example:
# docker compose run --rm analysis-env make all

.PHONY: all clean publish test

# Run the whole analysis from start to finish, including publishing the report.
all: publish

# Download the raw Iris data from the UCI Machine Learning Repository.
data/raw/iris.data: scripts/download_data.py src/download_data.py
	uv run python scripts/download_data.py \
	    --url=https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data \
	    --write-to=data/raw/iris.data

# Clean and validate the raw data, then split it into training and test sets.
data/processed/iris_clean.csv data/processed/iris_train.csv data/processed/iris_test.csv: data/raw/iris.data scripts/02_clean_validate_split.py src/validate_class_counts.py
	uv run python scripts/02_clean_validate_split.py \
	    --input-path=data/raw/iris.data \
	    --output-dir=data/processed \
	    --test-size=0.3 \
	    --seed=522

# Create the exploratory figures and the summary table from the training data.
results/feature_distributions.png results/petal_scatterplot.png results/summary_statistics.csv: data/processed/iris_train.csv scripts/03_eda.py src/calculate_summary_statistics.py
	uv run python scripts/03_eda.py \
	    --input-path=data/processed/iris_train.csv \
	    --output-dir=results

# Fit and evaluate the models, and save the result tables.
results/cv_results.csv results/test_metrics.csv results/confusion_matrix.csv results/species_metrics.csv results/sensitivity_analysis.csv: data/processed/iris_train.csv data/processed/iris_test.csv scripts/04_model_evaluation.py src/select_best_model.py
	uv run python scripts/04_model_evaluation.py \
	    --train-path=data/processed/iris_train.csv \
	    --test-path=data/processed/iris_test.csv \
	    --output-dir=results \
	    --seed=522

# Render the report from the .qmd file and every figure and table it displays.
analysis/iris-species-prediction.html: analysis/iris-species-prediction.qmd analysis/references.bib data/processed/iris_clean.csv data/processed/iris_test.csv \
results/feature_distributions.png results/petal_scatterplot.png results/summary_statistics.csv \
results/cv_results.csv results/test_metrics.csv results/confusion_matrix.csv results/species_metrics.csv results/sensitivity_analysis.csv
	uv run quarto render analysis/iris-species-prediction.qmd --to html

# Copy the rendered report to docs/index.html for GitHub Pages.
docs/index.html: analysis/iris-species-prediction.html
	cp analysis/iris-species-prediction.html docs/index.html

# Publish the report (only copies it again if the report changed).
publish: docs/index.html

# Delete everything the pipeline generates so make all starts fresh (docs/ is kept).
clean:
	rm -f data/raw/iris.data
	rm -f data/processed/iris_clean.csv data/processed/iris_train.csv data/processed/iris_test.csv
	rm -f results/*.png results/*.csv
	rm -f analysis/iris-species-prediction.html

# Run all the tests.
test:
	uv run python -m pytest