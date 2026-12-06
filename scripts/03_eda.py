"""Generate exploratory figures and summary statistics from the Iris training data."""

import os

import altair as alt
import click
import pandas as pd


@click.command()
@click.option(
    "--input-path",
    type=str,
    required=True,
    help="Path to the Iris training dataset.",
)
@click.option(
    "--output-dir",
    type=str,
    required=True,
    help="Directory to save exploratory figures and summary tables.",
)
def main(input_path, output_dir):
    """Perform exploratory data analysis on the Iris training dataset."""
    train_df = pd.read_csv(input_path)

    os.makedirs(output_dir, exist_ok=True)

    summary_table = train_df.groupby("species").agg(["mean", "std"]).round(2)

    summary_table.columns = [
        f"{measurement}_{statistic}" for measurement, statistic in summary_table.columns
    ]

    summary_table.to_csv(os.path.join(output_dir, "summary_statistics.csv"))

    train_long = train_df.melt(
        id_vars="species", var_name="measurement", value_name="cm"
    )

    feature_distributions = (
        alt.Chart(train_long)
        .mark_bar(opacity=0.6)
        .encode(
            x=alt.X("cm:Q", bin=alt.Bin(maxbins=20), title="Measurement (cm)"),
            y=alt.Y("count():Q", stack=None, title="Number of flowers"),
            color=alt.Color("species:N", title="Species"),
        )
        .properties(width=220, height=150)
        .facet(
            facet=alt.Facet("measurement:N", title=None),
            columns=2,
        )
    )

    feature_distributions.save(os.path.join(output_dir, "feature_distributions.png"))

    petal_scatterplot = (
        alt.Chart(train_df)
        .mark_circle(size=60, opacity=0.6)
        .encode(
            x=alt.X("petal_length:Q", title="Petal length (cm)"),
            y=alt.Y("petal_width:Q", title="Petal width (cm)"),
            color=alt.Color("species:N", title="Species"),
        )
    )

    petal_scatterplot.save(os.path.join(output_dir, "petal_scatterplot.png"))


if __name__ == "__main__":
    main()
