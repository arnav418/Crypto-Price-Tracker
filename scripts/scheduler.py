import schedule
import time

from main import main
from notifier import check_alerts
from report import generate_report   # 👈 ADD THIS

def job():
    print("\n🚀 Running Crypto Pipeline...")

    try:
        main()  # fetch + store
        check_alerts()  # email alerts
        generate_report()  # 👈 ADD THIS

        print("✅ Pipeline completed successfully!")

    except Exception as e:
        print("❌ Error:", e)


# ⏰ Schedule every 1 minute (testing)
schedule.every(1).minutes.do(job)

print("⏳ Scheduler started...")

# 👉 Run once immediately (IMPORTANT)
job()

# Run continuously
try:
    while True:
        schedule.run_pending()
        time.sleep(60)

except KeyboardInterrupt:
    print("\n🛑 Scheduler stopped by user")