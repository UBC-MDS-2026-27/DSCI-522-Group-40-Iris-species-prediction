"""Function to download a data file from a URL."""

import os

import requests


def download_data(url, write_to):
    """Download a file from a URL and save it to a local path.

    Parameters
    ----------
    url : str
        URL of the file to download. Must start with "http://" or "https://".
    write_to : str
        Path, including the file name, where the file will be saved.
        The destination folder is created if it does not exist.

    Returns
    -------
    int
        Number of bytes written to the file.

    Raises
    ------
    ValueError
        If the URL does not start with "http://" or "https://",
        or if the downloaded file is empty.
    requests.HTTPError
        If the server returns an error status code.
    """
    if not url.startswith(("http://", "https://")):
        raise ValueError("url must start with 'http://' or 'https://'.")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    if len(response.content) == 0:
        raise ValueError("The downloaded file is empty.")

    folder = os.path.dirname(write_to)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(write_to, "wb") as f:
        f.write(response.content)

    return len(response.content)
