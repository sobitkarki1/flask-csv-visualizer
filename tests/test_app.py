import io

import pytest

from flask_csv_visualizer import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True, SECRET_KEY="test-key")
    with app.test_client() as client:
        yield client


def test_index_starts_empty(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"CSV Visualizer" in response.data
    assert b"<table>" not in response.data


def test_upload_renders_csv_table(client):
    response = client.post(
        "/upload",
        data={"file": (io.BytesIO(b"name,value\nApple,10\nBanana,20\n"), "data.csv")},
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Current file" in response.data
    assert b"data.csv" in response.data
    assert b"<table>" in response.data
    assert b"Apple" in response.data
    assert b"20" in response.data
    assert b"Chart" in response.data


def test_upload_rejects_non_csv_file(client):
    response = client.post(
        "/upload",
        data={"file": (io.BytesIO(b"name,value"), "data.txt")},
        content_type="multipart/form-data",
    )

    assert response.status_code == 200
    assert b".csv extension" in response.data


def test_upload_requires_a_file(client):
    response = client.post("/upload", data={}, content_type="multipart/form-data")
    assert response.status_code == 200
    assert b"Please choose a CSV file" in response.data
