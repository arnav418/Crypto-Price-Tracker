import sqlite3
import pandas as pd

def analyze_data():
    conn = sqlite3.connect("db/crypto.db")

    query = "SELECT * FROM crypto_prices"
    df = pd.read_sql(query, conn)

    conn.close()

    # Convert timestamp
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Sort data
    df = df.sort_values(by=['id', 'timestamp'])

    # Moving averages
    df['7_day_avg'] = df.groupby('id')['price'].transform(lambda x: x.rolling(7).mean())
    df['30_day_avg'] = df.groupby('id')['price'].transform(lambda x: x.rolling(30).mean())

    print("📊 Analysis Result:")
    print(df.tail(10))

    return df


if __name__ == "__main__":
    analyze_data()