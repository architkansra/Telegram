# Zero-cost automation

# Building a Zero-Cost Automation Engine with Python and Local APIs

I used to spend hours manually copying data from one spreadsheet to another, or chasing emails to update a CRM status. It was tedious, error-prone, and completely uninspiring. Then I decided to build a simple automation pipeline using nothing but Python and free, open-source tools. The result? A system that runs on my laptop, costs me nothing but electricity, and handles the repetitive drudgery I hated.

Here is exactly how I built it, the tools I used, and the one trade-off you need to accept to keep it free.

## The Core Stack

To keep costs at zero, I avoided cloud-based automation platforms like Zapier or Make.com, which charge per task or have strict monthly limits. Instead, I relied on three pillars:

1.  **Python 3.10+**: The language itself is free. I use it for logic, data manipulation, and API calls.
2.  **Local Database (SQLite)**: No need for a cloud database. SQLite stores data locally on my machine. It’s file-based, fast, and requires no server management.
3.  **Free Tier APIs**: I use APIs that offer generous free tiers for low-volume usage, such as the free tier of OpenWeatherMap for data fetching or GitHub’s API for repository monitoring.

## Step 1: Setting Up the Environment

I start by creating a virtual environment to keep dependencies isolated. This ensures that my automation script doesn’t break when I update other Python packages.

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install requests pandas sqlite3
```

I use `requests` for HTTP calls, `pandas` for data manipulation, and `sqlite3` (built into Python) for database interactions.

## Step 2: Building the Data Fetcher

The first module I wrote fetches data from a free API. For example, I built a script that pulls daily weather data for a specific city.

```python
import requests
import sqlite3

def fetch_weather(city):
    api_key = "your_free_api_key"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    return response.json()

def save_to_db(data):
    conn = sqlite3.connect('weather_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temp REAL,
            humidity REAL,
            date TEXT
        )
    ''')
    cursor.execute('''
        INSERT INTO weather (city, temp, humidity, date)
        VALUES (?, ?, ?, ?)
    ''', (data['name'], data['main']['temp'], data['main']['humidity'], data['dt']))
    conn.commit()
    conn.close()
```

This script is simple: it fetches data and saves it to a local SQLite database. No cloud storage, no monthly fees.

## Step 3: Automating the Trigger

To run this automatically, I use Python’s built-in `schedule` library. It’s lightweight and perfect for local scripts.

```python
import schedule
import time

def job():
    data = fetch_weather("London")
    save_to_db(data)
    print("Data updated successfully.")

# Run every day at 8 AM
schedule.every().day.at("08:00").do(job)

while True:
    schedule.run_pending()
    time.sleep(60)
```

This script runs indefinitely, checking every minute if it’s time to execute the job. Since it’s local, it doesn’t consume API credits beyond the free tier limits.

## Step 4: Adding Error Handling

One honest limitation of this approach is that if your computer is off, the automation doesn’t run. Unlike cloud-based services, local automation depends on your machine being online and powered on. To mitigate this, I run the script on a Raspberry Pi that stays on 24/7, or I use a simple cron job on a Linux server if I have one.

I also added error handling to the script:

```python
try:
    data = fetch_weather("London")
    save_to_db(data)
except Exception as e:
    print(f"Error: {e}")
```

This ensures that if the API is down or the network fails, the script logs the error and continues running the next day.

## The Trade-Off

The main trade-off with zero-cost automation is **maintenance**. You are responsible for your own infrastructure. If the API changes its endpoint, you need to update your code. If your computer crashes, you need to restart the script. Cloud services handle this for you, but they charge for it. With zero-cost automation, you trade money for time and technical oversight.

## Conclusion

Building a zero-cost automation system with Python and local tools is entirely feasible. It requires a bit of setup and ongoing maintenance, but it gives you full control over your data and logic. For small-scale automations, personal projects, or learning purposes, it’s an excellent way to save money while gaining valuable coding skills.

Start small. Pick one repetitive task, write a script to automate it, and run it locally. You’ll be surprised at how much time you can save without spending a dime.
