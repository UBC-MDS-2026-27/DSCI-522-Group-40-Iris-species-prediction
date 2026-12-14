# Changelog

## Fixes from earlier feedback (Milestone 4)

### TA feedback

Milestones 1 and 2 both received full marks, with no corrective feedback from the TAs.

Milestone 3 received 99/100, with feedback identifying that the column-name validation check in `scripts/02_clean_validate_split.py` could never fail.

- **Column validation:** Removed the redundant column-name comparison and implemented validation of the actual parsed column count before assigning column names. Since the original UCI Iris dataset is headerless, this provides a meaningful structural validation check.
  - Added three automated tests covering insufficient columns, excessive columns, and incorrect parsed column counts.
  - All 24 automated tests passed inside Docker at the time of implementation.
  - Contributor: @ParvaFarsani
  - Pull request: [#120](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/120)
  - Status: Merged.

### Peer review feedback

Feedback was collected from all four reviewers in [Peer Review Issue #3](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/3). Overlapping suggestions have been consolidated and grouped by area.

#### Data cleaning and validation

- **@yuvrajwalia23:** Improve blank-row validation to detect leading, trailing, and internal blank rows.
- **@yuvrajwalia23:** Make the expected class counts configurable.
- **@adnan-ali-syed and @lsfe9:** Add automated tests for data validation and splitting.
- **@adnan-ali-syed:** Investigate the potential impact of identical observations appearing in both training and test sets.

#### Data download and computational environment

- **@adnan-ali-syed:** Automatically create the destination directory before downloading data.
- **@Lindalab:** Simplify Docker setup by making SSH and Git configuration optional for users reproducing the analysis.

#### Analysis report

- **@adnan-ali-syed:** Generate numerical results dynamically using inline code.
- **@adnan-ali-syed and @lsfe9:** Include institutional affiliations for the authors.
- **@adnan-ali-syed, @lsfe9, and @Lindalab:** Include the Iris dataset DOI.
- **@lsfe9:** Remove unnecessary row indices from tables.
- **@lsfe9:** Hide Python code in the rendered report.
- **@Lindalab:** Strengthen the motivation behind the research question.

#### Model evaluation

- **@Lindalab:** Explore hyperparameter tuning for k-nearest neighbours and logistic regression.
- **@Lindalab:** Include precision, recall, and F1-score for each species.
- **@yuvrajwalia23:** Use unrounded cross-validation scores for model selection.
- **@lsfe9:** Add automated tests for model evaluation.

### Implementation of peer review feedback

#### Data cleaning and validation

- **Configurable class counts:** Extracted the class-count validation logic into a reusable function and made the expected number of observations per species configurable, with a default of 50. Added six automated unit tests.

  - Reviewer: @yuvrajwalia23
  - Contributor: @ParvaFarsani
  - Pull request: [#103](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/103)
  - Status: Merged.

- **Blank-row validation:** Improved validation to detect leading, internal, and multiple trailing blank rows. One trailing blank line is intentionally allowed to maintain compatibility with the original UCI Iris dataset. Added six automated integration tests.

  - Reviewer: @yuvrajwalia23
  - Contributor: @ParvaFarsani
  - Pull request: [#104](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/104)
  - Status: Merged.

- **Independent test fixture:** Removed the blank-row validation tests' dependency on the downloaded raw dataset after generated data files were removed from version control. Added a dedicated test fixture and preserved all six existing test cases. Verified that `make test` succeeds without first running `make all`.

  - Contributor: @ParvaFarsani
  - Issue identified by: @cfigue09
  - Pull request: [#127](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/127)
  - Status: Merged.

- **Duplicate observations:** Investigated the concern raised by @adnan-ali-syed regarding identical observations appearing in both the training and test sets. Using the original stratified 70/30 split and random seed of 522, we identified three duplicate observations in the dataset, with one identical observation shared across the training and test sets.

  A sensitivity analysis was conducted by excluding the overlapping observation from the test set while keeping the trained logistic regression model unchanged. Test accuracy decreased from 95.56% to 95.45%, a difference of approximately 0.10 percentage points.

  These findings suggest that the overlapping observation has a negligible impact on the reported test accuracy for the current split. The original dataset and primary analysis were retained.

  - Contributor: @ParvaFarsani
  - Status: Addressed through sensitivity analysis.
  - Pull request: [#131](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/131)
  - Reproducibility: Integrated the sensitivity analysis into the model evaluation script and updated the Makefile dependencies. Results are automatically saved to `results/sensitivity_analysis.csv`.
  - Report integration: Added the methodology, dynamically generated numerical results, and limitations to the Quarto report.
  - Limitation: The analysis evaluates the existing trained model rather than retraining using duplicate-aware splitting.

- **Additional data validation and splitting tests:** Expanded automated test coverage by adding three integration tests for missing measurement values, unexpected species labels, and stratified train-test splitting. The splitting test verifies that each species has 35 training observations and 15 test observations. All three tests passed inside Docker.

  - Reviewers: @adnan-ali-syed and @lsfe9
  - Contributor: @ParvaFarsani
  - Pull request: [#131](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/131)
  - Status: Addressed.

#### Data download and computational environment

- **Automated testing environment:** Added pytest to the project dependencies and updated the Docker environment to support automated testing.

  - Supports automated testing feedback from @adnan-ali-syed and @lsfe9.
  - Contributor: @cfigue09
  - Pull request: [#99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/99)
  - Status: Merged.

- **Automatic download directory creation:** Refactored the data download logic into a reusable function that automatically creates the destination directory if it does not exist. Added five automated tests.

  - Reviewer: @adnan-ali-syed
  - Contributor: @cfigue09
  - Pull request: [#115](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/115)
  - Status: Merged.

- **Workflow automation:** Added a Makefile with `all`, `clean`, `publish`, and `test` targets to automate the analysis workflow. Configured file dependencies to avoid unnecessary execution, updated `.gitignore` to exclude generated files, and simplified the reproduction instructions in README.md.

  - Addresses the Milestone 4 workflow automation requirement.
  - Contributor: @cfigue09
  - Pull request: [#117](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/117)
  - Status: Merged.

#### Analysis report

- **Dynamic numerical results:** Replaced hardcoded numerical results with inline Python expressions that retrieve sample sizes, model accuracies, standard deviations, classification counts, and summary statistics from generated analysis outputs. Centralized CSV loading and removed redundant code. Following internal PR review, also made the selected model name, test accuracy, model selection rationale, confusion matrix caption, and corresponding interpretation dynamic.

  - Reviewer: @adnan-ali-syed
  - Contributor: @Nick-Petersen
  - Pull request: [#116](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/116)
  - Status: Merged.

- **Author affiliations and dataset DOI:** Added University of British Columbia affiliations for all four authors and included the Iris dataset DOI in the bibliography.

  - Reviewers: @adnan-ali-syed, @lsfe9, and @Lindalab
  - Contributor: @Nick-Petersen
  - Pull request: [#119](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/119)
  - Status: Merged.

- **Table formatting:** Removed unnecessary row indices from the report tables to improve readability.

  - Reviewer: @lsfe9
  - Contributor: @Nick-Petersen
  - Pull request: [#122](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/122)
  - Status: Merged.

- **Code visibility:** Hid Python code in the rendered report while preserving dynamically generated results and analysis outputs.

  - Reviewer: @lsfe9
  - Contributor: @Nick-Petersen
  - Pull request: [#123](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/123)
  - Status: Merged.

- **Research motivation:** Expanded the introduction to explain the importance of species classification in biology and taxonomy, the challenges associated with overlapping physical measurements, and the relevance of comparing simple machine learning models.

  - Reviewer: @Lindalab
  - Contributor: @Nick-Petersen
  - Pull request: [#125](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/125)
  - Status: Merged.

#### Exploratory data analysis

- **Reusable summary statistics function:** Extracted the calculation of exploratory summary statistics into a reusable function, integrated it into the EDA script, added five automated tests, and updated the corresponding Makefile dependency.
  - Addresses the Milestone 4 reusable function and testing requirements.
  - Contributor: @Nick-Petersen
  - Pull request: [#121](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/121)
  - Status: Merged.

#### Model evaluation

- **Model selection and automated testing:** Extracted model selection into a reusable function that compares unrounded cross-validation scores and uses lower standard deviation to break exact ties. Added four automated tests.

  - Reviewers: @yuvrajwalia23 and @lsfe9
  - Contributor: @AlexHe03
  - Pull request: [#109](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/109)
  - Status: Merged.

- **Hyperparameter tuning and per-species evaluation:** Implemented hyperparameter tuning for k-nearest neighbours and logistic regression using five-fold cross-validation on the training data. Saved selected hyperparameters and calculated precision, recall, F1-score, and support for each species on the held-out test set. Integrated these results into the analysis report and updated the workflow dependencies.

  - Reviewer: @Lindalab
  - Contributor: @AlexHe03
  - Pull request: [#124](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/124)
  - Status: Merged.

### Additional report corrections

During the final internal report review, NumPy integer representations such as `np.int64(43)` were identified in dynamically generated text. These values were converted to standard Python integers without hardcoding the results. The Methods section was also updated to accurately describe parsed-column-count validation and per-species evaluation metrics.

- Contributor: @ParvaFarsani
- Pull request: [#128](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/128)
- Status: Merged.

The supplementary sensitivity analysis was integrated into the Methods and Discussion sections of the Quarto report. All numerical findings are generated dynamically from the sensitivity analysis output. The report explains the effect of excluding overlapping test observations and acknowledges that the analysis does not assess retraining using duplicate-aware splitting.

- Contributor: @ParvaFarsani
- Testing: Successfully regenerated and reviewed the HTML report inside Docker.
- Status: Completed.

### Peer review suggestions deferred to future work

- **Optional Docker SSH and Git configuration:** @Lindalab suggested making SSH and Git configuration optional for users reproducing the analysis. The team retained the existing read-only mounts because they support the development workflow, including connecting Positron to the container and making Git commits from within it. According to the team's testing, these mounts do not interfere with `make all`, `make clean`, or `make test`. Changing the Docker configuration shortly before submission would require additional cross-platform testing on Windows and macOS.

  - Status: Deferred to future work.
  - Proposed improvement: Move development-specific SSH and Git mounts into a separate Docker Compose configuration file.

### Reusable functions and automated testing

All four team members contributed reusable functions integrated into the analysis workflow.

| Contributor    | Function                         | Automated tests | Pull request |
| -------------- | -------------------------------- | --------------: | ------------ |
| @ParvaFarsani  | `validate_class_counts()`        |               6 | #103         |
| @cfigue09      | `download_data()`                |               5 | #115         |
| @AlexHe03      | `select_best_model()`            |               4 | #109         |
| @Nick-Petersen | `calculate_summary_statistics()` |               5 | #121         |

An additional twelve integration tests cover blank-row validation, column-count validation, missing measurement values, unexpected species labels, and stratified splitting.

### Integration testing

The automated test suite was executed inside Docker using `make test`.

| Test module                            | Tests passed |
| -------------------------------------- | -----------: |
| `test_blank_row_validation.py`         |            6 |
| `test_calculate_summary_statistics.py` |            5 |
| `test_column_validation.py`            |            3 |
| `test_data_validation.py`              |            3 |
| `test_download_data.py`                |            5 |
| `test_select_best_model.py`            |            4 |
| `test_validate_class_counts.py`        |            6 |
| **Total**                              |       **32** |

All 32 automated tests passed inside Docker using `make test`.

The complete analysis workflow was successfully verified from scratch using `make clean` followed by `make all`. This included downloading the original dataset, cleaning and validating the data, generating exploratory figures and summary statistics, tuning and evaluating the models, performing the duplicate-observation sensitivity analysis, rendering the Quarto report, and publishing the HTML report to `docs/index.html`.

The rendered report was reviewed to confirm that the dynamically generated numerical results, per-species evaluation metrics, sensitivity analysis findings, and methodological descriptions are consistent with the generated analysis outputs.

### AI disclosure

ChatGPT assisted with organizing peer-review feedback, tracking pull requests, reviewing implementation details, and drafting and revising this changelog. The content was reviewed and verified by @ParvaFarsani.
