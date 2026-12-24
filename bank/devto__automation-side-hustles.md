# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I have built a side hustle that runs entirely on automated pipelines. The core of the system is a Python script that pulls data from a public API, transforms it, and writes the results into a Google Sheet via the Sheets API. I run the script on a free tier of Google Cloud Functions; the function is triggered by a Cloud Scheduler job that fires every six hours. The entire workflow costs less than five dollars per month.

**Step‑by‑step implementation**

1. **Choose a data source** – I use the OpenWeather API because it provides free access to current weather data for any location. The API returns JSON that I can parse with the `requests` library.
2. **Write the processing script** – The script (named `weather_etl.py`) does three things:  
   - Calls the API with a list of city IDs (I currently use 150 IDs).  
   - Extracts temperature, humidity, and description fields.  
   - Formats a row for the Google Sheet.  
   I keep the script under 120 lines and use `pandas` for data cleaning.
3. **Set up the Cloud Function** – I create a function named `weather_to_sheet`. The entry point reads environment variables for the API key and the Google service‑account credentials. The function returns a success status code; Cloud Scheduler treats any non‑zero exit as a failure.
4. **Create the Cloud Scheduler job** – I define a job that calls the function URL at six‑hour intervals. No cron syntax is needed; the UI handles the timing.
5. **Write data to Google Sheets** – I use the `google‑api‑python‑client` library. The script authenticates with the service account, opens the target spreadsheet, and appends the new row to a worksheet named “Log”. I have set up a header row that never changes, so appending is safe.
6. **Add a notification step** – When the script finishes, I trigger a Twilio webhook that sends an SMS to my phone with a short summary (e.g., “150 cities processed, max temp 32°C”). This gives me immediate feedback without checking the sheet.
7. **Monitoring and alerts** – I enable Cloud Logging and set a threshold that emails me if the function fails three times in a row. The email includes the error trace, so I can act quickly.

**Tools and numbers at a glance**

- **Programming language:** Python 3.11  
- **Libraries:** `requests`, `pandas`, `google-api-python-client`, `twilio`  
- **Cloud services:** Google Cloud Functions (free tier), Cloud Scheduler, Cloud Logging  
- **Data destination:** Google Sheets (shared with a collaborator)  
- **Notification channel:** Twilio SMS (cost about $0.01 per message)  
- **Volume handled:** 150 API calls per run, roughly 3,600 calls per month  
- **Maintenance time:** about three hours for initial setup, then roughly one hour per month for updates and bug fixes  

**One honest limitation**

The biggest trade‑off is the reliance on a third‑party API that may change its rate limits or pricing without notice. If the OpenWeather API tightens its free tier, the script could start failing or incur unexpected costs. I mitigate this by caching the last successful response for each city and falling back to a static dataset when the API is unreachable, but the system is still vulnerable to external service disruptions.

**Why this works as an evergreen side hustle**

- The code is language‑agnostic; you can rewrite it in Node.js, Go, or Bash if you prefer.
