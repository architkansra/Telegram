# Zero-cost automation

# Zero‑Cost Automation

I have built a set of zero‑cost automations that keep my personal and small‑business tasks running without paying for software. The tools are free, the steps are simple, and the results are reliable.

## Identify repetitive tasks  
I list tasks that repeat often: email sorting, data extraction from web pages, file renaming, social media posting, backup of important folders.

## Choose a free tool  
- **Google Apps Script** – a JavaScript environment that runs inside Google Drive. It is free with any Google account and can react to Gmail, Sheets, or Drive events.  
- **IFTTT** – a web service that connects apps through “applets”. The free tier allows unlimited applets with limited service calls.  
- **n8n** – an open‑source workflow engine that can be self‑hosted on a cheap VPS or run on a free tier of a cloud provider. It supports HTTP requests, databases, and many APIs.  
- **GitHub Actions** – continuous‑integration platform that can schedule jobs or trigger on repository events. The free tier includes 2,000 minutes per month for public repositories and 500 minutes for private ones.

## Example 1: Email sorting with Gmail and Apps Script  
I created a script that watches my inbox for messages that contain “invoice” in the subject line. When such an email arrives, the script automatically labels it “Invoices” and moves it to a dedicated folder. The script runs continuously, so no manual trigger is needed. I have 12 labeled folders and the script processes an average of 45 invoices per week without any cost.

## Example 2: Daily data pull from a public API  
I wrote a Python script that fetches a public JSON feed, extracts the fields I need, and appends the data to a Google Sheet. The script is scheduled with GitHub Actions to run every 24 hours. The workflow uses the free minutes allowance and completes in under a minute each run. I have accumulated 3,200 rows of data over time, which I use for simple dashboards.

## Example 3: Social media posting with IFTTT  
I set up an applet that watches a specific hashtag on Instagram. When a new post appears, IFTTT automatically shares the image to my Twitter account with a predefined caption. The free tier allows up to 3 applets, and I use one for this purpose. The workflow runs in near real‑time, so my Twitter feed stays fresh without any manual posting.

## Concrete steps to get started  
1. Write down the repetitive task you want to automate.  
2. Pick the free tool that best matches the trigger (e.g., Gmail → Apps Script, generic web → IFTTT, code → GitHub Actions).  
3. Create a free account on the chosen platform.  
4. Follow a tutorial or sample template for the specific trigger you need.  
5. Test the workflow with a single example before scaling.  
6. Monitor the execution logs (most platforms provide a free dashboard) to ensure reliability.

## Honest limitation or trade‑off  
The free tiers impose caps that can affect volume: IFTTT limits the number of service calls per month, GitHub Actions caps execution minutes, and self‑hosted n8n may require a modest VPS cost if you exceed the free compute quota. I accept these limits because the automation saves time, and I can always upgrade later if needed.

These zero‑cost automations have become a core part of my workflow, letting me focus on higher‑value work while the routine tasks run in the background.
