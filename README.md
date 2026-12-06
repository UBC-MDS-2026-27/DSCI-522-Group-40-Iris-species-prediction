# Iris Species Prediction

**DSCI 522 — Group 40**

## Project Overview

This project uses machine learning to predict Iris flower species based on sepal and petal measurements.

The dataset contains 150 flowers from three species: Setosa, Versicolor, and Virginica. Each flower has four measurements: sepal length, sepal width, petal length, and petal width.

The goal is to investigate how accurately machine learning models can classify Iris species using these measurements.


## Authors

- [Cesar Figueroa](https://github.com/cfigue09)
- [Nick Petersen](https://github.com/Nick-Petersen)
- [Parva Fazeli Farsani](https://github.com/ParvaFarsani)
- [Qibing He](https://github.com/AlexHe03)


## Methods

We compare three classification models:

- Dummy classifier
- K-nearest neighbors (kNN)
- Logistic regression

The data is divided into 70% training and 30% testing sets using stratified sampling. We use five-fold cross-validation to compare model performance on the training data.

The final logistic regression model is evaluated on the held-out test set using classification accuracy and a confusion matrix.

## Installation

This project uses Docker to provide a reproducible environment for running the Iris Species Prediction analysis. Docker includes the required Python dependencies and Quarto, so users do not need to install them separately.

### Prerequisites

Install the following software:

- [Git](https://git-scm.com/downloads)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

Make sure Docker Desktop is running before continuing.

The Docker Compose configuration also requires an SSH public key at `~/.ssh/id_ed25519.pub` and a Git configuration file at `~/.gitconfig`. Both files must exist before starting the container.

SSH key setup

The Docker environment requires an SSH public key at ~/.ssh/id_ed25519.pub.

If you do not already have an SSH key, generate one using:

ssh-keygen -t ed25519

Press Enter to accept the default file location (~/.ssh/id_ed25519) and follow the prompts to configure an optional passphrase.

If an SSH key already exists at that location, do not overwrite it.

You can verify that your public key exists by running:

ls ~/.ssh/id_ed25519.pub

The Docker Compose configuration also requires a Git configuration file at ~/.gitconfig. If it does not exist, configure your Git name and email using git config --global user.name and git config --global user.email with your own values.

### Clone the repository

Open a terminal (Terminal on macOS, or PowerShell or Git Bash on Windows) and run:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction.git
cd DSCI-522-Group-40-Iris-species-prediction
```

### Start the Docker environment

From the repository's root directory, run:

```bash
docker compose pull
docker compose up -d
```

These commands download the project's Docker image from Docker Hub and start the container in the background.

The repository is mounted at `/workspace` inside the container, so changes to project files are accessible both locally and inside Docker.

### Verify the environment

Check that Python and Quarto are available inside the container:

```bash
docker compose exec analysis-env uv run python --version
docker compose exec analysis-env quarto --version
```

You can also verify the main Python dependencies:

```bash
docker compose exec analysis-env uv run python -c "import pandas, sklearn, altair; print('All packages installed successfully!')"
```
## Reproducing the Analysis

Open a terminal in the repository root and run the commands below in order
after pulling the project image. Each command runs in a temporary Docker
container and saves its outputs in the local repository.

Each command is written on a single line so it works in macOS Terminal,
Git Bash, and Windows PowerShell.

### Download the raw data

```bash
docker compose run --rm analysis-env uv run python scripts/download_data.py --url=https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data --write-to=data/raw/iris.data
```

### Clean, validate, and split the data

```bash
docker compose run --rm analysis-env uv run python scripts/02_clean_validate_split.py --input-path=data/raw/iris.data --output-dir=data/processed --test-size=0.3 --seed=522
```

This creates the cleaned dataset and the stratified training and test sets.

### Generate exploratory results

```bash
docker compose run --rm analysis-env uv run python scripts/03_eda.py --input-path=data/processed/iris_train.csv --output-dir=results
```

This saves two plots and a summary statistics table in `results/`.

### Train and evaluate the models

```bash
docker compose run --rm analysis-env uv run python scripts/04_model_evaluation.py --train-path=data/processed/iris_train.csv --test-path=data/processed/iris_test.csv --output-dir=results --seed=522
```

This saves `cv_results.csv`, `test_metrics.csv`, and `confusion_matrix.csv`
in `results/`.

### Render the report

```bash
docker compose run --rm analysis-env uv run quarto render analysis/iris-species-prediction.qmd --to html
```

Open `analysis/iris-species-prediction.html` in your browser to view the report.

For development instructions, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Stopping the Docker Environment

When you have finished working, stop and remove the project's containers and network:

```bash
docker compose down
```

This does not delete the project files or generated reports stored in your local repository.

To restart the environment later, run:

```bash
docker compose up -d
```
### Troubleshooting on macOS

If rendering the report inside Docker fails with `OSError: [Errno 35] Resource deadlock avoided`, one possible cause is that project files are stored in iCloud Drive but are not downloaded locally.

Right-click the project folder in Finder, select **Download Now** or **Keep Downloaded**, and retry the rendering command once the files are available locally.

This solution was successfully tested during reproducibility testing on macOS.

### Docker port 2222 is already allocated

If `docker compose up -d` fails because port 2222 is already allocated, another Docker container may already be using that port.

1. Run `docker ps` to identify the container using port 2222.
2. If the container is no longer needed, stop it using `docker stop <container_id>`.
3. Retry `docker compose up -d`.

This issue was encountered and successfully resolved during reproducibility testing on macOS.

## Results

The logistic regression model achieved approximately **97.8% accuracy** on the held-out test set, correctly classifying 44 out of 45 observations.

The results suggest that sepal and petal measurements can be used to distinguish the three Iris species with high accuracy on this dataset. However, the dataset is small, so these results may not generalize to more diverse flower populations or measurement conditions.



## Project Structure

```text
.
├── analysis/
│   ├── iris-species-prediction.qmd
│   ├── iris-species-prediction.html
│   └── references.bib
├── data/
│   ├── raw/
│   │   └── iris.data
│   └── processed/
│       ├── iris_clean.csv
│       ├── iris_train.csv
│       └── iris_test.csv
├── docs/
│   └── index.html
├── results/
│   ├── feature_distributions.png
│   ├── petal_scatterplot.png
│   ├── summary_statistics.csv
│   ├── cv_results.csv
│   ├── test_metrics.csv
│   └── confusion_matrix.csv
├── scripts/
│   ├── download_data.py
│   ├── 02_clean_validate_split.py
│   ├── 03_eda.py
│   └── 04_model_evaluation.py
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE.md
├── docker-compose.yml
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

This layout shows the project after running the workflow. The scripts save processed data in `data/processed/` and figures and tables in `results/`. Quarto uses those outputs to generate the report, and `docs/index.html` is the published copy served by GitHub Pages.


## Published Report

The complete Quarto report is available online through GitHub Pages:

[View the published Iris Species Prediction report](https://ubc-mds-2026-27.github.io/DSCI-522-Group-40-Iris-species-prediction/)

The report includes the Summary, Introduction, Methods, Results, Discussion, visualizations, and references.

The rendered HTML report is also available in the repository at `analysis/iris-species-prediction.html`.

The `docs/index.html` file contains the published version of the report used by GitHub Pages.


## References

References for the dataset, statistical methods, machine learning tools, and data organization are maintained in `analysis/references.bib`.

These include the UCI Iris dataset, Fisher (1936), Pedregosa et al. (2011), and Wickham (2014).

## License

The project code is licensed under the MIT License.

The original report text, figures, and tables are licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) license.

See [LICENSE.md](LICENSE.md) for details.


## Generative AI Use

Generative AI tools, including ChatGPT and Claude, were used to assist with documentation drafting, Git workflow guidance, troubleshooting, and reviewing reproducibility instructions.

ChatGPT was used to support documentation, Git and GitHub workflows, and troubleshooting. Claude was used to suggest a solution to the SSL certificate verification issue encountered when downloading the Iris dataset on Windows.

AI-assisted content and technical suggestions were reviewed and tested by project contributors before inclusion.

Examples of AI prompts and troubleshooting questions used during the project include:

- "Help write reproducibility instructions for a Python project using uv and Quarto."
- "How can I troubleshoot a Quarto report that times out while starting a Jupyter kernel?"
- "Suggest relevant academic references for an Iris species classification report."
- Windows SSL certificate verification troubleshooting (Claude; exact prompt not recorded).