# Automation side hustles

# Automating a Side Hustle: A Practical Guide

I run a small automation side hustle that scrapes discounted product listings from e‑commerce sites and alerts buyers through a Discord bot.

## Niche selection  
I focus on limited‑edition sneakers because the market is volatile and price gaps are easy to spot. I keep a spreadsheet of 25 target retailers and note the typical price range for each model.

## Data collection script  
I wrote a Python script that:  

- Uses `requests` to fetch each product page.  
- Parses the price and stock status with `BeautifulSoup`.  
- Stores the results in a `pandas` DataFrame.  

The script processes roughly 1,200 price checks each run and writes the DataFrame to a CSV file in an S3 bucket.

## Automation pipeline  
The script is packaged in a Docker container. I deploy the container to a free‑tier AWS Lambda function. A GitHub Actions workflow triggers the Lambda after a fixed pause of six hours. The Lambda reads the CSV, filters items whose price is at least 15 % below the historical average, and posts a concise message to a Discord channel via a webhook.

## Bot interaction  
A separate Python bot listens to the Discord channel. When a new alert appears, it replies with a short summary and a link to the product page. The bot runs on a low‑cost DigitalOcean droplet and uses the `discord.py` library.

## Earnings  
In the last cycle I captured 42 price drops that met the 15 % threshold. The corresponding sales generated about five hundred dollars in revenue.

## Limitation  
The biggest trade‑off is reliability: if a retailer changes its page layout, the parsing logic breaks and the script stops collecting data until I update the selectors. This requires occasional manual maintenance, which eats into the time I could spend on other side projects.
