import sqlite3

def init_db():
    conn = sqlite3.connect("db/crypto.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crypto_prices (
            id TEXT,
            name TEXT,
            price REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def store_data(data):
    conn = sqlite3.connect("db/crypto.db")
    cursor = conn.cursor()

    for coin in data:
        cursor.execute("""
            INSERT INTO crypto_prices (id, name, price)
            VALUES (?, ?, ?)
        """, (coin['id'], coin['name'], coin['current_price']))

    conn.commit()
    conn.close()