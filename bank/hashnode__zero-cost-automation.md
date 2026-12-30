# Zero-cost automation

# Building a Zero-Cost Automation Workflow with Python and Cron

I used to spend hours every week manually copying data from one spreadsheet to another, then emailing a PDF report to my clients. It was tedious, prone to human error, and frankly, boring. Last year, I decided to stop doing it manually. I built a simple automation pipeline that runs on my local machine for free, using Python and a built-in scheduler. It costs me nothing but electricity and a few hours of setup time.

Here is exactly how I did it, the tools I used, and one specific limitation you need to watch out for.

## The Tools

You don’t need expensive software like Zapier or Make.com. You just need:

1.  **Python 3.9+**: Downloaded from python.org. It’s free and open-source.
2.  **Pandas**: A Python library for data manipulation. Install it via `pip install pandas`.
3.  **Smtplib**: A built-in Python library for sending emails. No extra installation needed.
4.  **Cron (Linux/macOS) or Task Scheduler (Windows)**: Built into your operating system.

## Step 1: The Data Extraction Script

I wrote a Python script called `extract_data.py`. It does three things:

1.  Reads a CSV file from a shared drive.
2.  Cleans the data (removes duplicates, formats dates).
3.  Saves the cleaned data as a new CSV file.

```python
import pandas as pd
import os

# Define paths
input_path = '/path/to/input_data.csv'
output_path = '/path/to/cleaned_data.csv'

# Read data
df = pd.read_csv(input_path)

# Clean data
df.drop_duplicates(inplace=True)
df['date'] = pd.to_datetime(df['date'])

# Save cleaned data
df.to_csv(output_path, index=False)
print("Data cleaned and saved.")
```

## Step 2: The Reporting Script

Next, I created `send_report.py`. This script takes the cleaned data, converts it to a PDF, and emails it to my client.

```python
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

# Generate PDF from CSV (using a simple HTML table for this example)
df = pd.read_csv('/path/to/cleaned_data.csv')
html_table = df.to_html(index=False)

# Create email
msg = MIMEMultipart()
msg['From'] = 'your_email@gmail.com'
msg['To'] = 'client@example.com'
msg['Subject'] = 'Weekly Report'

body = f"<html><body><h1>Weekly Report</h1>{html_table}</body></html>"
msg.attach(MIMEText(body, 'html'))

# Attach PDF (assuming you have a PDF file generated)
# In a real scenario, you'd use a library like reportlab or weasyprint
# For simplicity, let's assume we have a PDF file
pdf_path = '/path/to/report.pdf'
with open(pdf_path, "rb") as attachment:
    part = MIMEBase('application', 'octet-stream')
    part.set_payload(attachment.read())
    encoders.encode_base64(part)
    part.add_header(
        'Content-Disposition',
        f"attachment; filename= {os.path.basename(pdf_path)}",
    )
    msg.attach(part)

# Send email
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login('your_email@gmail.com', 'your_app_password')
server.send_message(msg)
server.quit()
print("Email sent successfully.")
```

## Step 3: Scheduling with Cron

On macOS or Linux, I use `cron` to run these scripts automatically. I opened the cron editor with `crontab -e` and added these lines:

```bash
# Run data extraction every Monday at 8 AM
0 8 * * 1 /usr/bin/python3 /path/to/extract_data.py

# Run report sending every Monday at 9 AM
0 9 * * 1 /usr/bin/python3 /path/to/send_report.py
```

On Windows, I use the Task Scheduler to create two tasks that run the same scripts at the same times.

## The One Honest Limitation

The biggest trade-off with this zero-cost approach is **local dependency**. If your computer is off, the automation doesn’t run. Unlike cloud-based tools like Zapier, which run on their servers, my Python scripts run on my machine. If my laptop is in sleep mode or my home internet goes down, the task might fail.

To mitigate this, I keep my computer on a schedule (e.g., it wakes up at 7:30 AM) and use a tool like `pm2` or a simple loop in Python to retry the script if it fails. It’s not perfect, but for a small business or personal project, it’s reliable enough and costs nothing.

## Why This Works

-   **No Monthly Fees**: You’re not paying $20/month for a SaaS tool.
-   **Full Control**: You can customize every step of the process.
-   **Scalable**: You can add more scripts and tasks as your needs grow.

If you’re comfortable with a little bit of code, this is the most cost-effective way to automate repetitive tasks. Start small, test thoroughly, and then let the machine do the work.
