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
