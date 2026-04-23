import pandas as pd
import psycopg2
from config.config import DB_CONFIG

def upload_excel_to_db(file_path):
    try:
        df = pd.read_excel(file_path)

        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        for _, row in df.iterrows():
            cursor.execute(
                """
                INSERT INTO sales (date, amount, product_name, quantity)
                VALUES (%s, %s, %s, %s)
                """,
                (row['date'], row['amount'], row['product_name'], row['quantity'])
            )

        conn.commit()
        conn.close()

        print("✅ Excel data uploaded successfully!")

    except Exception as e:
        print("❌ Excel Upload Error:", e)