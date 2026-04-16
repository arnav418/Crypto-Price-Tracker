# 🚀 Crypto Price Tracker & Notifier

## 📌 Overview

This project is a real-time **Crypto Price Monitoring System** that fetches live cryptocurrency data, stores it in a database, performs time-series analysis, and triggers email alerts based on price thresholds.

The system runs automatically using a scheduler, making it a complete end-to-end data pipeline.

---

## 🧩 Architecture

API → Python → SQLite → Analysis → Email Alerts → Scheduler

---

## ⚙️ Tech Stack

- **Python** (Requests, Pandas, SQLite3, Schedule, smtplib)
- **SQLite** (Database)
- **REST API** (CoinGecko)
- **Email (SMTP)** (Gmail App Password)
- **Automation** (Schedule)

---

## 🔥 Features

- ✅ Real-time crypto price fetching
- ✅ Historical data storage (SQLite)
- ✅ Time-series analysis (moving averages)
- ✅ Threshold-based email alerts
- ✅ Automated scheduler (runs periodically)
- ✅ Modular pipeline design

---

## 📂 Project Structure

```
crypto-price-tracker/
│
├── db/
│   └── crypto.db
│
├── scripts/
│   ├── fetch_data.py
│   ├── store_data.py
│   ├── analysis.py
│   ├── notifier.py
│   ├── scheduler.py
│   └── main.py
│
├── config/
│   └── settings.json
│
├── reports/
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/crypto-price-tracker.git
cd crypto-price-tracker
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Configure Email Alerts

Create `config/settings.json`:

```json
{
  "email": "your_email@gmail.com",
  "password": "your_app_password",
  "alerts": {
    "bitcoin": 70000,
    "ethereum": 2000
  }
}
```

⚠️ Use Gmail App Password (not your real password)

---

### 4. Run Pipeline

```bash
python scripts/main.py
```

---

### 5. Run Scheduler

```bash
python scripts/scheduler.py
```

---

## 📊 Output

- SQLite database storing crypto price history
- Console analysis (moving averages)
- Email alerts when thresholds are triggered

---

## 🧠 Key Learnings

- Built real-time data pipeline
- Implemented time-series analysis
- Integrated email notification system
- Automated workflows using scheduling

---

## 🚀 Future Improvements

- Add dashboard visualization
- Deploy on cloud
- Add multiple user alerts

---

## 👨‍💻 Author

**Arnav Priyadarshi**
