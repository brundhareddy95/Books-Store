from flask import Flask, jsonify, render_template
from db import get_connection

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/revenue')
def total_revenue():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(total_amount) FROM Orders")
    result = cursor.fetchone()[0]
    return jsonify({"revenue": float(result)})

@app.route('/api/sales_by_genre')
def sales_by_genre():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.Genre, SUM(o.Quantity) AS total
        FROM Orders o JOIN Books b ON o.Book_ID = b.Book_ID
        GROUP BY b.Genre
    """)
    data = [{"genre": row[0], "total": row[1]} for row in cursor.fetchall()]
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
# Add more routes for top books, monthly orders, stock remaining, etc.