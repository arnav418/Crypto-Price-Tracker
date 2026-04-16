import sqlite3
import smtplib
import json
from email.mime.text import MIMEText

def load_config():
    with open("config/settings.json") as f:
        return json.load(f)

def get_latest_prices():
    conn = sqlite3.connect("db/crypto.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, price 
        FROM crypto_prices
        WHERE timestamp = (SELECT MAX(timestamp) FROM crypto_prices)
    """)

    data = cursor.fetchall()
    conn.close()

    return dict(data)

def send_email(subject, body, config):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = config["email"]
    msg["To"] = config["email"]

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(config["email"], config["password"])
        server.send_message(msg)

def check_alerts():
    config = load_config()
    prices = get_latest_prices()

    for coin, threshold in config["alerts"].items():
        if coin in prices and prices[coin] < threshold:
            subject = f"🚨 Alert: {coin} price dropped!"
            body = f"{coin} is now ${prices[coin]} (threshold: ${threshold})"

            send_email(subject, body, config)
            print(f"📧 Alert sent for {coin}")

if __name__ == "__main__":
    check_alerts()