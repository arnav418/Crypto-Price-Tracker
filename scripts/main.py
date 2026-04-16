from fetch_data import fetch_crypto_data
from store_data import init_db, store_data

def main():
    print("📡 Fetching crypto data...")
    data = fetch_crypto_data()

    print("💾 Initializing DB...")
    init_db()

    print("📥 Storing data...")
    store_data(data)

    print("✅ Data stored successfully!")

if __name__ == "__main__":
    main()