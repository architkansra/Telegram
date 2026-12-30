# Automation side hustles

# Automation Side Hustles

I discovered a way to turn repetitive chores into a small, recurring income stream by building simple automated workflows. The process is straightforward, requires only a few tools, and can be scaled to multiple clients.

## Spot the Repetitive Task  
In my freelance writing work I was spending about 3 hours each week copying data from a CSV export into a Google Sheet and then formatting it for a client report. The same 30‑minute email reply routine ate up another 2 hours weekly. Those tasks were perfect candidates for automation because they followed a clear pattern and required no creative decision‑making.

## Choose the Right Tools  
I used a combination of three tools that are widely available and inexpensive:

1. **Python** with the `pandas` library for data cleaning.  
2. **Google Apps Script** to write the cleaned data directly into a Google Sheet.  
3. **Make (formerly Integromat)** to trigger the script whenever a new CSV file appears in a designated Dropbox folder.

Each tool has a free tier that covers the volume I was handling, and the total monthly cost stays under $10.

## Build the Workflow – Step by Step  

1. **Create the Python script**  
   ```python
   import pandas as pd
   import gspread
   from oauth2client.service_account import ServiceAccountCredentials

   # Load CSV
   df = pd.read_csv('export.csv')
   # Clean data (example: drop empty rows, fill missing values)
   df = df.dropna(how='all').fillna('N/A')
   # Prepare Google Sheet connection
   scope = ['https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive']
   creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
   client = gspread.authorize(creds)
   sheet = client.open('ClientReport').sheet1
   # Write rows
   sheet.clear()
   sheet.append_rows(df.values.tolist())
   ```
   The script runs in under 2 minutes and processes 500 rows per execution.

2. **Set up the trigger in Make**  
   - Add a *Watch Files* module pointing to the Dropbox folder.  
   - Connect the *Google Sheets* module to the same sheet used by the script.  
   - Use the *Webhooks* module to send a POST request to a small Flask endpoint that executes the Python script via a cloud function (e.g., AWS Lambda).  
   - The whole scenario finishes in about 3 minutes from file drop to sheet update.

3. **Test and refine**  
   I ran the scenario with a sample CSV containing 100 rows. The sheet reflected the updated data within 4 minutes, confirming the end‑to‑end flow worked. I then scheduled the scenario to run automatically after each file drop, eliminating manual steps.

## Turn It Into a Side Hustle  

- **Pricing model**: I charge a one‑time setup fee of $200 to configure the client’s folder, script, and Make scenario. After that, I bill $15 per month for monitoring and minor tweaks.  
- **Client example**: A small e‑commerce store pays $200 for the initial setup and $15 monthly for the automated report. That translates to a $180 annual recurring revenue stream with only a few hours of my time each month.

## Honest Limitation  
The biggest trade‑off is maintenance. When the source CSV format changes — adding new columns or altering delimiter — the Python script must be updated. Each revision typically consumes 2–3 hours of my time, and I need to allocate a small budget for the cloud function hosting
