# Automation side hustles

# Automation Side Hustles

I have turned my knack for building repeatable digital workflows into a side hustle that generates steady income while I focus on other projects. The core of the business is simple: find a tedious, rule‑based task, automate it with a tool that fits the client’s stack, and deliver the finished result for a flat monthly fee. Below is a concrete walk‑through of the process, the tools I use, the numbers I charge, and the one trade‑off I keep honest about.

## Step 1 – Spot a high‑frequency manual process  
The first thing I do is watch a client’s daily routine for at least 15 minutes and note any repetitive action that takes 5–30 minutes each time. Common examples are:

* pulling new leads from a public directory and entering them into a spreadsheet  
* copying email attachments into a folder hierarchy  
* generating a weekly report from three separate SaaS dashboards  

I ask the client to keep a tally of how many times the task repeats in a typical cycle. The count becomes the basis for pricing.

## Step 2 – Choose the automation engine  
I match the task’s technical requirements to a platform:

* **Zapier** – best for SaaS‑to‑SaaS connections (e.g., Google Forms → Airtable).  
* **Make (formerly Integromat)** – ideal for multi‑step visual workflows with routers and aggregators.  
* **Python scripts** – used when the data source is a website that needs scraping (e.g., with BeautifulSoup and Selenium).  
* **Airtable API** – provides a lightweight database that can be updated via HTTP requests.  

For the lead‑extraction example I selected Python + Selenium because the target site required interaction with a JavaScript‑loaded table.

## Step 3 – Build the workflow  
I break the build into three phases:

1. **Prototype** – Write a short script that logs into the site, scrolls to the table, and extracts the fields I need. I test it on a single page to verify accuracy.  
2. **Iterate** – Add a loop to handle pagination, store each record in a local CSV, and then push the CSV to Airtable via its REST endpoint. I also add error handling for occasional CAPTCHAs; if a CAPTCHA appears, the script pauses for 2 minutes and retries.  
3. **Package** – Wrap the script in a Docker container, set up a cron job on a low‑cost VPS (digital‑ocean droplet, $5/month), and create a simple webhook endpoint using Flask that the client can call manually or schedule via Zapier.

## Step 4 – Test with a real client  
I run the prototype for a full cycle (the client’s typical workload) and measure the time saved. In one case the script reduced a 2‑hour manual process to 5 minutes of client‑side verification, freeing roughly 8 hours per month. I charge a flat fee of $150 per month, which translates to a $18.75 hourly rate for the client — well below the market average for a developer.

## Step 5 – Deliver and iterate  
After the client signs off, I hand over:

* a short README that explains how to trigger the workflow (a single “Run” button in a web UI I build with Streamlit)  
* a monthly usage report that shows the number of records processed and the time saved  
* a backup of the Docker image and the cron schedule instructions  

I schedule a 30‑minute check‑in call every quarter to confirm the automation still meets the client’s evolving needs and to discuss any new tasks that could
