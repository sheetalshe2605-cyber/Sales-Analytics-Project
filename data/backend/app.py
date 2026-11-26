from flask import Flask, jsonify, render_template
import sqlite3
import os


app = Flask(
    __name__,
    template_folder="../templates" ,
    static_folder="../static"
    )


# Database ka path
DATABASE = os.path.join(
    os.path.dirname(__file__),
    "../data/sales.db"
)


# Database connection function
def get_connection():

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    return connection


# Home page
@app.route("/")
def home():

    return render_template("index.html")


# Summary API
@app.route("/api/summary")
def summary():

    connection = get_connection()

    result = connection.execute("""
        SELECT
            SUM(Sales) AS total_sales,
            SUM(Profit) AS total_profit,
            SUM(Quantity) AS total_quantity,
            COUNT(*) AS total_orders,
            AVG(Profit_Margin) AS avg_margin
        FROM sales
    """).fetchone()

    connection.close()

    return jsonify({

        "total_sales":
            result["total_sales"] or 0,

        "total_profit":
            result["total_profit"] or 0,

        "total_quantity":
            result["total_quantity"] or 0,

        "total_orders":
            result["total_orders"] or 0,

        "avg_margin":
            result["avg_margin"] or 0
    })


# Category sales API
@app.route("/api/category-sales")
def category_sales():

    connection = get_connection()

    rows = connection.execute("""
        SELECT
            Category,
            SUM(Sales) AS total_sales
        FROM sales
        GROUP BY Category
        ORDER BY total_sales DESC
    """).fetchall()

    connection.close()

    return jsonify([
        dict(row)
        for row in rows
    ])


# Region sales API
@app.route("/api/region-sales")
def region_sales():

    connection = get_connection()

    rows = connection.execute("""
        SELECT
            Region,
            SUM(Sales) AS total_sales
        FROM sales
        GROUP BY Region
        ORDER BY total_sales DESC
    """).fetchall()

    connection.close()

    return jsonify([
        dict(row)
        for row in rows
    ])


# Monthly sales API
@app.route("/api/monthly-sales")
def monthly_sales():

    connection = get_connection()

    rows = connection.execute("""
        SELECT
            substr(Date, 1, 7) AS month,
            SUM(Sales) AS total_sales
        FROM sales
        GROUP BY month
        ORDER BY month
    """).fetchall()

    connection.close()

    return jsonify([
        dict(row)
        for row in rows
    ])


# Product performance API
@app.route("/api/products")
def products():

    connection = get_connection()

    rows = connection.execute("""
        SELECT
            Product,
            SUM(Sales) AS total_sales,
            SUM(Profit) AS total_profit,
            SUM(Quantity) AS total_quantity
        FROM sales
        GROUP BY Product
        ORDER BY total_sales DESC
    """).fetchall()

    connection.close()

    return jsonify([
        dict(row)
        for row in rows
    ])


# Complete sales records API
@app.route("/api/sales")
def sales():

    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM sales
        ORDER BY Date
    """).fetchall()

    connection.close()

    return jsonify([
        dict(row)
        for row in rows
    ])


# Flask start
if __name__ == "__main__":

    app.run(debug=True)