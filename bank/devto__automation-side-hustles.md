# Automation side hustles

# Automating Side Hustles: A Hands‑On Guide

I discovered a side hustle that runs on its own while I sleep. Below is the exact workflow I follow, the tools I rely on, and the honest limitation that shapes the trade‑off.

## Pick a repeatable micro‑task  
I focus on tasks that require little human judgment but deliver clear value, such as extracting contact information from public directories, converting Word documents to PDF, or generating SEO‑friendly meta tags. The key is that the output can be delivered in a standard format (CSV, PDF, JSON) that clients can consume instantly.

## Write a small script  
I code in Python 3.11. The core libraries are `requests` for HTTP calls, `BeautifulSoup` for HTML parsing, and `pandas` for data organization. For PDF conversion I use `pdfkit` with wkhtmltopdf installed on the server. The script is under 150 lines, making it easy to maintain.

## Test locally  
I run the script against a sample set of 200 URLs and check that the CSV output contains the expected columns with no missing values. I also verify that the PDF conversion preserves formatting for a handful of documents.

## Set up a low‑cost server  
I rent a $5‑per‑month droplet from a cloud provider. The server runs Ubuntu 22.04, and I install Python, the required libraries, and a cron job that executes the script hourly. The cron entry looks like `0 * * * * /usr/bin/python3 /home/ubuntu/hustle.py`.

## Find clients  
I list the service on freelance marketplaces and in niche forums where small business owners discuss workflow automation. My profile highlights the price per run: $5 for a CSV extraction of up to 500 rows, $10 for a PDF conversion of up to 20 pages. Clients typically place orders through a simple Google Form that feeds directly into my order queue.

## Automate delivery  
When a new order arrives, a webhook triggers a Python routine that runs the appropriate script, writes the output to a designated folder, and emails the file to the client using the `smtplib` library. I configure the email template once and reuse it for every delivery, which eliminates manual steps.

## Monitor and iterate  
I check the server logs once a day to ensure the cron job completed without errors. If a site changes its HTML structure, I update the parsing logic and redeploy the script. The entire cycle from order to delivery takes less than five minutes of active work each week.

## Honest limitation  
The main trade‑off is ongoing maintenance. The scripts must be tweaked whenever the source websites change their layout or when a client requests a new output format. This requires a modest time commitment each week, and occasional downtime can affect cash flow.

By following these concrete steps, I run a side hustle that generates recurring income with minimal day‑to‑day effort, while accepting the responsibility of keeping the automation up to date. The framework works for anyone willing to write a short script, host it cheaply, and market a clear, repeatable service.
