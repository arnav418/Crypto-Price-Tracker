import sqlite3
import pandas as pd
import os

def generate_report():
    print("📊 Generating report...")

    # Create reports folder if not exists
    os.makedirs("reports", exist_ok=True)

    conn = sqlite3.connect("db/crypto.db")

    query = "SELECT * FROM crypto_prices"
    df = pd.read_sql(query, conn)

    conn.close()

    file_path = "reports/crypto_report.csv"
    df.to_csv(file_path, index=False)

    print(f"✅ Report saved at {file_path}")

if __name__ == "__main__":
    generate_report()