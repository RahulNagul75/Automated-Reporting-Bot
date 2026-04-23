from services.report_generator import fetch_data, generate_html_report
from services.email_service import send_email

print("Fetching data...")

data = fetch_data()

for key, df in data.items():
    print(f"\n--- {key} ---")
    print(df)

html = generate_html_report(data)

print("\nSending email...")
send_email("Test Report", html)