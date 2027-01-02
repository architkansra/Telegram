# Automation side hustles

# I Built a $2,000/Month Passive Income Stream Using Python and No-Code Tools (Here’s Exactly How)

Most people think "passive income" means doing nothing. It doesn’t. It means doing the hard work once, then letting code do the heavy lifting forever after.

I spent three years testing different automation side hustles. I tried dropshipping (too much customer service), affiliate marketing blogs (too slow to rank), and print-on-demand (low margins). The one that actually stuck? **Automated data aggregation and reporting for small businesses.**

Here is the exact system I built. It costs almost nothing to run, and it scales because it’s code, not my time.

## The Core Idea

Small businesses have data, but they don’t have time to analyze it. They have spreadsheets, Google Analytics accounts, and social media metrics, but they don’t know what to do with them.

My service: I build a simple dashboard that pulls data from three sources (Google Analytics, Facebook Ads, and their own CRM) and sends a weekly PDF report to their email.

They pay me $200–$500/month per client. I spend about 2 hours setting it up, and then maybe 15 minutes a month to check if the automation broke.

## The Tech Stack (Simple & Cheap)

You don’t need to be a senior engineer. You need to know basic Python or be willing to use no-code tools. I used a mix of both.

1.  **Data Collection:** Python scripts using `requests` and `pandas`.
2.  **Scheduling:** GitHub Actions (free) or a cheap VPS like DigitalOcean ($5/month).
3.  **PDF Generation:** `reportlab` or `weasyprint` in Python.
4.  **Email:** SMTP via SendGrid or Mailgun (free tiers available).

## Step-by-Step Build

### Step 1: Choose One Niche

Don’t try to serve everyone. Pick one. I chose **local dental practices**. They have high customer lifetime value, they spend money on ads, and they are usually run by dentists who are great at dentistry but terrible at data.

### Step 2: Connect the Data Sources

I wrote a Python script that authenticates with the Google Analytics API and the Facebook Marketing API.

*   **Google Analytics:** Pulls session data, top pages, and conversion rates.
*   **Facebook Ads:** Pulls spend, clicks, and cost per acquisition (CPA).
*   **CRM:** I used a simple CSV export from their practice management software (like Dentrix or OpenDental).

**The Trick:** Don’t try to build a real-time dashboard. Build a *weekly snapshot*. It’s easier to debug and less prone to API rate limits.

### Step 3: Create the Report Template

I used `weasyprint` to convert HTML/CSS into a clean, professional PDF.

```python
from weasyprint import HTML

html_content = """
<h1>Weekly Performance Report</h1>
<p>Total Sessions: {{ sessions }}</p>
<p>Total Spend: {{ spend }}</p>
<p>Cost Per Acquisition: {{ cpa }}</p>
"""

# Render to PDF
HTML(string=html_content).write_pdf("report.pdf")
```

This is the core of the product. It’s simple, but it looks expensive because it’s tailored to their brand colors.

### Step 4: Automate the Delivery

I set up a GitHub Actions workflow that runs every Monday at 8 AM UTC.

1.  The script fetches the data.
2.  It calculates the metrics.
3.  It generates the PDF.
4.  It sends the PDF via email using `smtplib`.

If the script fails, GitHub sends me an email alert. I fix it, and the system resumes.

## The Limitation (The Honest Truth)

This isn’t truly "set and forget." APIs change. Facebook updates its API every 6 months. Google changes its authentication flow.

My limitation: **I have to maintain the scripts.** If I don’t check in once a month, the reports stop coming. This is why I charge a monthly fee, not a one-time fee. I’m selling reliability, not just code.

Also, you need to be good at customer communication. If a client asks, "Why did my CPA go up?" you need to be able to explain the data. If you can’t explain the numbers, they’ll cancel.

## How to Get Your First Client

1.  **Build the Demo:** Create a fake report for a fictional dental practice. Make it look beautiful.
2.  **Cold Email:** Send 50 emails to local dentists. Subject line: "I analyzed your last 30 days of ad spend. Here’s what I found."
3.  **Offer a Free Trial:** Give them 2 weeks of free reports. If they see the value, they’ll pay.

## Why This Works as a Side Hustle

*   **Low Overhead:** You only need a laptop and a free GitHub account.
*   **Scalable:** Once you have the script working for one dentist, you can clone it for 100 others. You just need to swap out the API keys.
*   **Recurring Revenue:** You get paid every month, regardless of whether you do any work that month.

I started with 3 clients. I now have 12. I spend about 10 hours a week on this. It’s not get-rich-quick, but it’s get-rich-consistent.

If you want to start, pick one niche, build one report, and send it to 10 people. Don’t overthink the code. Overthink the value.
