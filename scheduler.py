from apscheduler.schedulers.blocking import BlockingScheduler
from services.report_generator import fetch_data, generate_html_report
from services.email_service import send_email
from services.excel_uploader import upload_excel_to_db

def job():
    try:
        print("Uploading Excel data...")
        upload_excel_to_db("data/sales.xlsx")

        print("Fetching data...")
        data = fetch_data()

        print("Generating report...")
        report = generate_html_report(data)

        print("Sending email...")
        send_email("📊 Daily Report", report)

        print("✅ Job completed!")

    except Exception as e:
        print("❌ Error:", e)
        send_email("⚠️ Error in Reporting Bot", str(e))

def start_scheduler():
    scheduler = BlockingScheduler()

    # 🔥 CHANGE HERE
    scheduler.add_job(job, 'interval', minutes=1)  # for testing

    print("⏰ Scheduler started...")
    scheduler.start()