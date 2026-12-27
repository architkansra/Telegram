# Zero-cost automation

# Zero-Cost Automation That Doesn't Feel Like a Hack

I’ve always preferred building systems that work quietly in the background without adding a monthly bill. A few years ago, I needed to pull structured data from a handful of public APIs every morning, format it, and drop it into a shared spreadsheet. I didn’t want to pay for a SaaS tool, and I didn’t want to maintain a always-on server. What followed was a zero-cost automation stack that’s been running reliably since, using only free tiers and a bit of scripting.

### The stack I use

**1. GitHub Actions (free tier)**
I schedule a workflow to run every day at a fixed time. The free tier gives you 2,000 minutes per month, which is more than enough for lightweight scripts. The workflow triggers a simple `curl` or `python` script, does the heavy lifting, and pushes the result somewhere useful.

**2. Google Sheets + Apps Script**
Instead of a paid database, I write the output directly into a Google Sheet. Apps Script is free, has a generous quota, and the Sheet acts as both a UI and a lightweight storage layer. I can share the Sheet with teammates or clients in seconds.

**3. IFTTT (free plan) for simple triggers**
For “if this then that” moments—like posting a new article to Twitter or logging a weather alert—I use IFTTT’s free plan. It’s not suited for complex logic, but for glue work it’s hard to beat.

### Step-by-step: How I set up a daily data pull

1. **Create a new repository** on GitHub (public or private, it doesn’t matter for free tiers).
2. **Add a workflow file** `.github/workflows/daily.yml`:
   ```yaml
   name: Daily Data Pull
   
   on:
     schedule:
       - cron: '0 8 * * *'  # Runs at 8:00 AM UTC every day
   
   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout repo
           uses: actions/checkout@v4
         
         - name: Run script
           run: python fetch_and_write.py
   ```
3. **Write `fetch_and_write.py`**—a short script that calls the API, formats JSON into CSV, and uses Google Apps Script’s `UrlFetchApp` to POST the data into the Sheet. The script lives in the repo; the Sheet has the Apps Script project bound to it.
4. **Set up the Apps Script side**—a function like `appendData(range, values)` that pushes rows into the next empty row. I grant the script the minimal permissions needed, and it runs silently each time the workflow fires.
5. **Verify once, then let it run**—the first run may ask for authorization, but after that it’s fully automated.

### What I’ve saved

- **~$30–$50/month** in subscription fees compared to a typical “data ingestion” SaaS product.
- **~2 hours/week** of manual copy-pasting, which adds up to roughly 100 hours over a year.
- **Zero server costs**, because GitHub Actions’ free minutes and Google’s free quotas cover the load comfortably for personal-to-small-team workloads.

### The one honest limitation

The free tiers impose quiet ceilings. GitHub Actions cuts off after 2,000 minutes/month; if your script grows more complex or runs more frequently, you’ll hit a wall. Google Apps Script has daily execution quotas and a hard runtime limit per script (about 6 minutes per run). IFTTT’s free plan sometimes delays triggers by 15–30 minutes. These aren’t deal-breakers for most personal projects, but they
