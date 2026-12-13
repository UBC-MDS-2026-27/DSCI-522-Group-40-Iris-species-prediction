"""Tests for the download_data function."""

import pytest

from src.download_data import download_data

IRIS_URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
)


def test_download_data_returns_number_of_bytes(tmp_path):
    output_file = tmp_path / "iris.data"
    n_bytes = download_data(IRIS_URL, str(output_file))
    assert n_bytes == 4551
    assert output_file.exists()


def test_download_data_saves_expected_content(tmp_path):
    output_file = tmp_path / "iris.data"
    download_data(IRIS_URL, str(output_file))
    first_line = output_file.read_text().splitlines()[0]
    assert first_line == "5.1,3.5,1.4,0.2,Iris-setosa"


def test_download_data_overwrites_existing_file(tmp_path):
    output_file = tmp_path / "iris.data"
    output_file.write_text("old content")
    download_data(IRIS_URL, str(output_file))
    assert "old content" not in output_file.read_text()


def test_download_data_rejects_invalid_url(tmp_path):
    output_file = tmp_path / "iris.data"
    with pytest.raises(ValueError):
        download_data("not-a-url", str(output_file))

def test_download_data_creates_missing_folder(tmp_path):
    output_file = tmp_path / "new_folder" / "iris.data"
    download_data(IRIS_URL, str(output_file))
    assert output_file.exists()