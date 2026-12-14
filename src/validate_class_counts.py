"""Validate the expected class distribution of the Iris dataset."""


def validate_class_counts(iris, expected_count=50):
    """
    Validate that each Iris species has the expected number of observations.

    Parameters
    ----------
    iris : pandas.DataFrame
        Dataset containing a species column.
    expected_count : int, default=50
        Expected number of observations per species.

    Returns
    -------
    None
        Returns None if validation passes.

    Raises
    ------
    ValueError
        If the expected count is invalid, the species categories
        are incorrect, or the species counts do not match.
    """
    if not isinstance(expected_count, int) or expected_count < 1:
        raise ValueError("Expected count must be a positive integer.")

    expected_species = {"setosa", "versicolor", "virginica"}

    if set(iris["species"]) != expected_species:
        raise ValueError("The dataset contains incorrect species categories.")

    species_counts = iris["species"].value_counts()

    if not (species_counts == expected_count).all():
        raise ValueError(
            f"Expected {expected_count} observations for each Iris species."
        )
