automated-reporting-bot/
│
├── config/
│   └── config.py
│
├── db/
│   └── db_connection.py
│
├── queries/
│   └── queries.py
│
├── services/
│   ├── report_generator.py
│   ├── email_service.py
│   └── excel_uploader.py
│
├── scheduler/
│   └── scheduler.py
│
├── data/
│   └── sales.xlsx
│
├── main.py
├── test_excel.py
├── requirements.txt

Install Dependencies
pip install -r requirements.txt

Configure Database
Update credentials in:
config/config.py
DB_CONFIG = {
    "host": "localhost",
    "database": "your_database_name",
    "user": "postgres",
    "password": "your_password",
    "port": "5432"
}

Configure Email
EMAIL_CONFIG = {
    "sender": "your_email@gmail.com",
    "password": "your_app_password",
    "receiver": "your_email@gmail.com"
}


Prepare Excel File
Place Excel file at:
data/sales.xlsx
Format:
date	amount	product_name	quantity


How to Run
Test Excel Upload
python test_excel.py

Run Full Application
python main.py


Scheduling

Edit timing in:

scheduler/scheduler.py

Example:

scheduler.add_job(job, 'cron', hour=9, minute=0)   # Daily at 9 PM

Workflow
Excel → PostgreSQL → Data Processing → Email Report