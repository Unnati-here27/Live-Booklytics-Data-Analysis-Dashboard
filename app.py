
from flask import Flask, jsonify
import sqlite3
import pandas as pd
from pathlib import Path
from flask import Flask, jsonify, render_template
app = Flask(__name__)

DB_PATH = Path(__file__).resolve().parent / "books.db"


# Fetch data from database
def get_data():

    con = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM books", con
    )

    con.close()

    return df

# home route
@app.route("/")
def home():
    return render_template("index.html")
# def home():

#     return "Book Analytics API is running successfully!"


# API 1: Get all books
@app.route("/api/books")
def get_books():

    df = get_data()

    return jsonify(df.to_dict(orient="records"))


# API 2: Get summary
@app.route("/api/summary")
def get_summary():

    df = get_data()

    if df.empty:
        return jsonify({"message": "No book data found"}), 404

    summary = {

        "total_books": int(len(df)),

        "average_price": round(
            float(df["price"].mean()), 2
        ),

        "highest_price": round(
            float(df["price"].max()), 2
        ),

        "lowest_price": round(
            float(df["price"].min()), 2
        ),

        "in_stock": int(
            df["availability"].str.contains(
                "In stock",
                case=False,
                na=False
            ).sum()
        )
    }

    return jsonify(summary)


# API 3: Get rating distribution
@app.route("/api/ratings")
def get_ratings():

    df = get_data()

    ratings = df["rating"].value_counts().to_dict()

    return jsonify(ratings)


if __name__ == "__main__":

    app.run(debug=True)
