# Flask CSV Visualizer

A small Flask app for uploading CSV files and viewing them as tables or simple charts.

Browser demo: https://sobitkarki1.github.io/flask-csv-visualizer/

PyPI: https://pypi.org/project/flask-csv-visualizer/0.1.0/

## Install

```powershell
py -m pip install flask-csv-visualizer
flask-csv-visualizer
```

Open `http://127.0.0.1:5000`.

## Run locally

```powershell
py -m pip install -e .
py -m flask_csv_visualizer
```

Open `http://127.0.0.1:5000`.

You can also start the development app with:

```powershell
py -m flask --app app run --debug
```

## Tests

```powershell
py -m pip install -e ".[test]"
py -m pytest
```

## Production

Set `SECRET_KEY` to a stable private value. In development, Flask generates a temporary key.
