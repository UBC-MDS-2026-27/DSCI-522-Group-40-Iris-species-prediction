"""Function to download a data file from a URL."""

import requests


def download_data(url, write_to):
    """Download a file from a URL and save it to a local path.

    Parameters
    ----------
    url : str
        URL of the file to download. Must start with "http://" or "https://".
    write_to : str
        Path, including the file name, where the file will be saved.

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