# Automation side hustles

# Automating My Side Hustle: A Practical Blueprint

I run an automation side hustle that scrapes product listings from niche forums and republishes them on a marketplace, using Python scripts and cloud services. The operation brings in a steady supplemental income while requiring only a few hours of hands‑on work each week.

## Choosing the Niche  
I focus on vintage sneakers because the market is active but not saturated. The niche has enough demand to generate sales without heavy advertising spend.

## Building the Scraper  
I wrote a Python 3.11 script that:

- Sends HTTP requests to the forum’s public pages using the `requests` library.  
- Parses HTML with `BeautifulSoup` to extract title, price, and image URL.  
- Appends each record to a CSV file stored in a Google Sheet via the `gspread` library.  

The script runs on a free‑tier AWS Lambda function, which is triggered by an EventBridge schedule once every 24 hours. The Lambda has 128 MB of memory and completes in under 30 seconds per run.

## Automating the Listing Process  
Zapier connects the Google Sheet to my eBay seller account:

1. A new row in the sheet triggers a Zap.  
2. The Zap formats the data into an eBay API request using the `python-eBay` client.  
3. The listing is created automatically, with a pre‑written description and photos pulled from the CSV.  

Each Zap run costs about $0.10 in Zapier tasks, and I typically process 30 new items per week, resulting in roughly $3 in monthly Zapier fees.

## Time Investment  
The initial setup took about 15 hours of work. After that, I spend roughly 2–3 hours per week monitoring the Lambda logs and handling occasional eBay API errors. The ongoing maintenance is minimal, allowing me to focus on other side projects.

## Honest Limitation  
The main trade‑off is the upfront cost of cloud credits and a modest learning curve for Python scripting. Newcomers may need to invest in a paid IDE or paid cloud usage to get past the initial hurdle, which can be a barrier for those with limited capital.

## Tools Summary  
- Python 3.11, `requests`, `BeautifulSoup`, `gspread`  
- AWS Lambda (free tier) + EventBridge schedule  
- Zapier (basic plan) + eBay API client  
- Google Sheets for data storage  

This blueprint shows that an automation side hustle can be launched with modest technical effort, clear metrics, and a manageable time commitment. The key is to pick a focused niche, automate data collection, and let integration platforms handle the sales posting. The limitation is the initial setup cost and skill requirement, but the long‑term efficiency gains make it a viable option for anyone looking to add passive income.
