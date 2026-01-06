from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/clean-data", methods=["POST"])
def clean_data():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]

    df = pd.read_csv(file)

    if "glucose" not in df.columns:
        return jsonify({"error": "CSV must contain 'glucose' column"})

    # Convert to numeric
    df["glucose"] = pd.to_numeric(df["glucose"], errors="coerce")

    # Fill missing values
    df["glucose"].fillna(df["glucose"].mean(), inplace=True)

    # Unit conversion
    if "unit" in df.columns:
        df.loc[df["unit"] == "mg/dL", "glucose"] /= 18
        df["unit"] = "mmol/L"

    # Remove outliers (IQR)
    Q1 = df["glucose"].quantile(0.25)
    Q3 = df["glucose"].quantile(0.75)
    IQR = Q3 - Q1

    df = df[(df["glucose"] >= Q1 - 1.5 * IQR) &
            (df["glucose"] <= Q3 + 1.5 * IQR)]

    # Normalize
    df["glucose_normalized"] = (
        df["glucose"] - df["glucose"].min()
    ) / (
        df["glucose"].max() - df["glucose"].min()
    )

    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
