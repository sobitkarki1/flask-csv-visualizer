import csv
import io
import os

from flask import Flask, redirect, render_template, request, session, url_for


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32)
    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

    if test_config:
        app.config.update(test_config)

    @app.route("/", methods=["GET"])
    def index():
        return render_template(
            "index.html",
            headers=session.get("csv_headers", []),
            rows=session.get("csv_rows", []),
            filename=session.get("csv_filename"),
            chart=session.get("csv_chart"),
            error=None,
        )

    @app.route("/upload", methods=["POST"])
    def upload():
        file = request.files.get("file")
        if not file or not file.filename:
            return render_template("index.html", headers=[], rows=[], filename=None, chart=None,
                                   error="Please choose a CSV file.")

        if not file.filename.lower().endswith(".csv"):
            return render_template("index.html", headers=[], rows=[], filename=None, chart=None,
                                   error="Please upload a file with a .csv extension.")

        try:
            text = file.stream.read().decode("utf-8-sig")
            reader = csv.DictReader(io.StringIO(text))
            if not reader.fieldnames:
                raise ValueError("The CSV file does not contain headers.")

            headers = [
                header.strip() or f"Column {index + 1}"
                for index, header in enumerate(reader.fieldnames)
            ]
            rows = [
                [row.get(original_header, "") or "" for original_header in reader.fieldnames]
                for row in reader
            ]
        except (UnicodeDecodeError, csv.Error, ValueError) as error:
            return render_template("index.html", headers=[], rows=[], filename=None, chart=None,
                                   error=f"Could not read CSV file: {error}")

        chart = None
        for column_index, header in enumerate(headers):
            parsed_values = []
            for row in rows:
                try:
                    parsed_values.append(float(row[column_index]))
                except (TypeError, ValueError):
                    break
            else:
                if parsed_values:
                    maximum = max(parsed_values) or 1
                    chart = {
                        "label": header,
                        "bars": [
                            {"label": row[0], "value": value}
                            for row, value in zip(rows, parsed_values)
                        ],
                        "maximum": maximum,
                    }
                    break

        session["csv_headers"] = headers
        session["csv_rows"] = rows
        session["csv_filename"] = file.filename
        session["csv_chart"] = chart
        return redirect(url_for("index"))

    return app


app = create_app()
