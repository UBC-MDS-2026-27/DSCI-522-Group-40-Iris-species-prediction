"""Download the raw Iris data set from the UCI Machine Learning Repository.

The file is saved exactly as it is served, without any cleaning.
"""

import click
import requests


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
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    with open(write_to, "wb") as f:
        f.write(response.content)


if __name__ == "__main__":
    main()
