"""Download the raw Iris data set from the UCI Machine Learning Repository.

The file is saved exactly as it is served, without any cleaning.
"""

import os
import sys

import click

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.download_data import download_data


@click.command()
@click.option("--url", type=str, required=True, help="URL of the raw Iris data file.")
@click.option(
    "--write-to",
    type=str,
    required=True,
    help="Path, including the file name, where the raw data will be saved.",
)
def main(url, write_to):
    """Download the raw Iris data from URL and save it to WRITE_TO."""
    download_data(url, write_to)


if __name__ == "__main__":
    main()
