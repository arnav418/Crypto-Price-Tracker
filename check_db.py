import sqlite3

conn = sqlite3.connect("db/crypto.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM crypto_prices LIMIT 5")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()