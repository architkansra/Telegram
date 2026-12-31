# Automation side hustles

# Automating a Side Hustle: A Practical Guide

I started my automation side hustle after realizing that repetitive tasks were stealing hours from my day. By turning those tasks into self‑running workflows, I now earn a steady supplemental income without lifting a finger for the daily grind.

## 1. Spot the Repetitive Task  
The first step is to list every chore you do more than once a week. In my case, I manually copied new product listings from a supplier’s CSV file into a Google Sheet and then posted each item to a Facebook group. That manual loop took about an hour each day.

## 2. Choose the Right Tool  
I evaluated three options before settling on **Zapier** because it required no code and integrated directly with the supplier’s API, Google Sheets, and Facebook. Alternatives such as **Make** (formerly Integromat) and a **Python script** using the `requests` library were viable, but Zapier’s visual editor let me see the entire flow at a glance.

## 3. Build the Workflow  
- **Trigger**: New CSV row added to a specific Google Sheet folder.  
- **Action 1**: Zapier parses the row, extracts the product title, price, and image URL.  
- **Action 2**: It creates a new post in a Facebook group using the group’s API token.  
- **Action 3**: A Slack notification is sent to me confirming the post.

I used the built‑in “Formatter” step to clean up whitespace and the “Filter” step to ensure only listings with a price above $20 were posted. The entire sequence runs in under two minutes from the moment the CSV file lands in the folder.

## 4. Test and Refine  
I ran the Zap for three days with a test CSV containing ten rows. The first run posted all ten items correctly, but the second run missed two because the supplier changed the column order. I added a “Formatter” step that maps column names dynamically, which eliminated the miss. After that, the automation has been 100 % reliable for the past several weeks.

## 5. Scale the Income  
Each posted listing generates an average of three leads. With ten listings per day, I now see roughly 30 leads per week, which translates to about $500 in affiliate commissions. The workflow runs continuously, so the time investment is limited to occasional checks for API changes.

## Honest Limitation  
The main trade‑off is the initial setup time. Building the Zap took roughly eight hours of trial and error, and any change in the supplier’s API requires a quick re‑configuration. While the ongoing maintenance is minimal, the upfront effort can be a barrier for those looking for instant returns.

## Tools and Resources I Used  
- **Zapier** (free tier for up to 100 tasks per month)  
- **Google Sheets** (as the data hub)  
- **Facebook Graph API** (access token stored securely in Zapier)  
- **Slack** (for status alerts)  

If you prefer code over visual editors, a simple Python script using `pandas` to read the CSV and `selenium` to automate the Facebook posting can achieve the same result. The key is to keep the logic modular so that swapping one component does not break the whole chain.

By automating this repetitive side task, I turned a daily chore into a passive revenue stream. The process is repeatable for any similar workflow — just identify the task, pick a connector, build the steps, test, and monitor. The only constant is the need to stay aware of changes in the external services you rely on.
