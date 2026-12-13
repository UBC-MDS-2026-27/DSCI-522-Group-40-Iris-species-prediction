# Changelog

## Fixes from earlier feedback (Milestone 4)

### TA feedback

Milestones 1 and 2 both received full marks, with no corrective feedback from the TAs.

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

- **Configurable class counts:** Extracted the class-count validation logic into a reusable function and made the expected number of observations per species configurable, with a default of 50. Added six automated unit tests, all of which passed in Docker.
  - Reviewer: @yuvrajwalia23
  - Contributor: @ParvaFarsani
  - Pull request: [#103](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/103)
  - Status: Awaiting merge.

- **Blank-row validation:** Improved validation to detect leading, internal, and multiple trailing blank rows. One trailing blank line is intentionally allowed to maintain compatibility with the original UCI Iris dataset. Added six automated integration tests, all of which passed in Docker.
  - Reviewer: @yuvrajwalia23
  - Contributor: @ParvaFarsani
  - Pull request: [#104](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/104)
  - Status: Awaiting merge.

#### Data download and computational environment

- **Automated testing environment:** Added pytest to the project dependencies and updated the Docker environment to support automated testing.
  - Supports automated testing feedback from @adnan-ali-syed and @lsfe9.
  - Contributor: @cfigue09
  - Pull request: [#99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/99)
  - Status: Merged.

#### Model evaluation

- **Model selection and automated testing:** Extracted model selection into a reusable function that compares unrounded cross-validation scores and uses lower standard deviation to break exact ties. Added four automated tests.
  - Reviewers: @yuvrajwalia23 and @lsfe9
  - Contributor: @AlexHe03
  - Pull request: [#109](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-40-Iris-species-prediction/pull/109)
  - Status: Awaiting merge.
