import pandas as pd
from db.db_connection import get_connection
from queries.queries import QUERIES

def fetch_data():
    conn = get_connection()
    data = {}

    if conn:
        for key, query in QUERIES.items():
            df = pd.read_sql(query, conn)
            data[key] = df

        conn.close()

    return data

def generate_html_report(data):
    html = """
    <html>
    <head>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            padding: 20px;
        }
        .container {
            background: white;
            padding: 20px;
            border-radius: 10px;
        }
        h2 {
            color: #2c3e50;
        }
        .card {
            display: inline-block;
            width: 30%;
            margin: 10px;
            padding: 15px;
            border-radius: 10px;
            color: white;
            text-align: center;
            font-size: 18px;
        }
        .sales { background-color: #27ae60; }
        .users { background-color: #2980b9; }
        .date { background-color: #8e44ad; }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        table, th, td {
            border: 1px solid #ddd;
        }
        th {
            background-color: #2c3e50;
            color: white;
            padding: 10px;
        }
        td {
            padding: 8px;
            text-align: center;
        }
    </style>
    </head>
    <body>
        <div class="container">
            <h2>📊 Daily Business Report</h2>
    """

    # Extract values
    if not data['daily_sales'].empty:
        total = data['daily_sales']['total_sales'].iloc[0]
        date = data['daily_sales']['date'].iloc[0]
    else:
        total, date = 0, "N/A"

    if not data['new_users'].empty:
        users = data['new_users']['count'].iloc[0]
    else:
        users = 0

    # Cards UI
    html += f"""
        <div class="card date">📅 Date<br><b>{date}</b></div>
        <div class="card sales">💰 Sales<br><b>₹{total}</b></div>
        <div class="card users">👥 Users<br><b>{users}</b></div>
    """

    # Table
    html += "<h3>🏆 Top Products</h3>"
    html += data['top_products'].to_html(index=False)

    html += """
        </div>
    </body>
    </html>
    """

    return html