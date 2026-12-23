# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run Scripts for Free

I used to pay $29 a month for a workflow tool that emailed me when a product price dropped. The tool worked, but I was paying for something my laptop could do while idle. I replaced it with a 40-line Python script and a free scheduled job. That was the moment I stopped treating automation as a subscription and started treating it as a skill.

## The zero-cost stack I actually run

These are the tools I keep installed and configured. None of them require a credit card to start.

- **Linux or WSL** for the shell environment
- **Bash and cron** for scheduling on a machine I already own
- **Python 3** for logic, parsing, and API calls
- **GitHub Actions** for cloud-based scheduling without maintaining a server
- **Google Apps Script** for automating Google Sheets, Gmail, and Drive
- **SQLite** for local storage instead of a paid database

## Concrete example: a price monitor

I built a script that checks a product page, extracts the current price, compares it to the last recorded price, and sends me an email only when the price drops.

**Tools:** Python, `requests`, `BeautifulSoup`, `smtplib`, `sqlite3`, and `cron`.

**Numbers:** It checks 12 product URLs, runs every 6 hours, completes in about 8 seconds, and stores 300 price records in a 200 KB SQLite file.

### Step-by-step setup

1. Install Python 3 and pip if they are not already present.
2. Create a project folder and a `requirements.txt` file:
   ```
   requests
   beautifulsoup4
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Write the monitor script (`monitor.py`). Key components:
   - Fetch the page with `requests.get()`.
   - Parse the price element with `BeautifulSoup`.
   - Read the previous price from `prices.db` using `sqlite3`.
   - If the new price is lower, send an email through an SMTP server and update the database.
5. Test it manually:
   ```bash
   python3 monitor.py
   ```
6. Schedule it with cron. Open your crontab:
   ```bash
   crontab -e
   ```
   Add this line to run every 6 hours:
   ```
   0 */6 * * * /usr/bin/python3 /home/yourname/automation/monitor.py >> /home/yourname/automation/monitor.log 2>&1
   ```

## Moving to the cloud without paying

If I do not want to leave a computer running at home, I use GitHub Actions. A free account includes enough monthly build minutes for small scheduled jobs.

I create a `.github/workflows/monitor.yml` file:

```yaml
name: Price Monitor
on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run monitor
        env:
          EMAIL_USER: ${{ secrets.EMAIL_USER }}
          EMAIL_PASS: ${{ secrets.EMAIL_PASS }}
        run: python3 monitor.py
```

Secrets like email credentials live in the repository settings, never in the code itself.

## Google Apps Script for spreadsheet glue

For tasks inside Google Workspace, I write Google Apps Script.
