# Zero-cost automation

# Zero-Cost Automation: Building a Self-Running Business Without Spending a Dime

I used to think that automation required a monthly subscription to Zapier, a paid CRM, and a dedicated server. I was wrong. Over the last few years, I’ve built a fully automated lead generation and outreach system that costs me exactly $0 to run, aside from the time I spend building it.

The secret isn’t finding a cheaper tool; it’s combining free-tier APIs, open-source software, and native platform features so tightly that they feel like a single product.

Here is exactly how I built it, the specific tools I use, and one major trade-off you need to accept.

## The Core Philosophy: Leverage Free Tiers Aggressively

Most automation platforms offer a "free forever" plan that is generous enough for small-to-medium operations if you don’t mind some manual intervention or slower speeds. My stack relies on three pillars:

1.  **Trigger:** GitHub Actions (for scheduled tasks) or native platform webhooks.
2.  **Logic:** Python scripts running on free-tier cloud functions (like Vercel or Render) or locally on my machine.
3.  **Action:** Native APIs of platforms like LinkedIn, Twitter (X), or Email providers.

## Step 1: The Trigger – GitHub Actions

I don’t pay for a scheduler. I use GitHub Actions. It’s free for public repositories and offers 2,000 minutes per month for private ones, which is plenty for daily or hourly checks.

I set up a simple YAML file that triggers a workflow every 24 hours. This workflow pulls my Python script, runs it, and sends the output.

```yaml
name: Daily Outreach
on:
  schedule:
    - cron: '0 9 * * *' # Runs at 9 AM UTC
  workflow_dispatch:

jobs:
  run-script:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run script
        run: python main.py
        env:
          LINKEDIN_TOKEN: ${{ secrets.LINKEDIN_TOKEN }}
          EMAIL_API_KEY: ${{ secrets.EMAIL_API_KEY }}
```

## Step 2: The Logic – Python and Free APIs

My Python script does the heavy lifting. It doesn’t use a paid middleware. Instead, it interacts directly with platforms.

### 1. Lead Sourcing
I use the **LinkedIn API** (via a free tier or a self-hosted instance of a tool like `linkedin-api` if you’re technical) to find prospects. Alternatively, I use **Google Sheets** as a database. I manually add leads to a Google Sheet, and my script reads it via the Google Sheets API (free tier allows 100 requests per 100 seconds, which is plenty for small lists).

### 2. Personalization
I use **OpenAI’s free tier** (or a local LLM like Llama 3 via Ollama) to generate personalized messages. If you don’t want to pay for API calls, you can use a simple template system in Python that inserts variables like `{{First Name}}` and `{{Company}}` into pre-written templates.

### 3. Outreach
For email, I use **Mailgun’s free tier** (1,000 emails/month) or **SendGrid’s free tier** (100 emails/day). For social media, I use the native APIs of LinkedIn or Twitter.

## Step 3: The Action – Sending the Message

Here’s a simplified Python snippet that shows how I send a personalized email using the free tier of Mailgun:

```python
import mailgun_sdk
import os

def send_outreach(to_email, first_name, company):
    mailgun = mailgun_sdk.MailgunClient(api_key=os.environ['MAILGUN_API_KEY'], domain=os.environ['MAILGUN_DOMAIN'])
    
    message = mailgun.messages.create(
        from_email="you@yourdomain.com",
        to=[to_email],
        subject=f"Quick question about {company}",
        text=f"Hi {first_name},\n\nI noticed you're working at {company}. I have a quick idea that might help you scale. Are you open to a 5-minute chat?\n\nBest,\n[Your Name]"
    )
    return message
```

## The One Honest Limitation: Fragility

The biggest trade-off with zero-cost automation is **fragility**. When you rely on free tiers and native APIs, you are at the mercy of platform changes.

*   **LinkedIn changes its API** frequently. My script might break overnight if they update their endpoint.
*   **Rate limits** are strict. If you exceed them, you get banned temporarily.
*   **No dedicated support.** If something goes wrong, you’re reading documentation and debugging on your own.

I accept this because the cost is zero. If the script breaks, I fix it. If it works, I save hundreds of dollars a month.

## Tools I Use (All Free)

*   **GitHub Actions:** For scheduling and running scripts.
*   **Python:** For logic and API calls.
*   **Google Sheets:** As a simple database for leads.
*   **Mailgun/SendGrid Free Tier:** For email delivery.
*   **Vercel/Render Free Tier:** If I need a more complex web app to host my script.
*   **Ollama (Local):** For AI personalization without API costs.

## How to Get Started

1.  **Pick one task:** Don’t try to automate everything. Start with lead sourcing or email outreach.
2.  **Use a free tier:** Sign up for Mailgun, SendGrid, or GitHub.
3.  **Write a simple script:** Use Python. It’s the most versatile.
4.  **Test manually:** Run your script locally before putting it in GitHub Actions.
5.  **Monitor:** Check your email and platform accounts daily for the first week to ensure nothing is broken.

Zero-cost automation isn’t about finding a magic tool. It’s about being willing to write a few lines of code and accept that your system might need occasional maintenance. For most solopreneurs and small teams, this is the most sustainable way to scale without burning cash.
