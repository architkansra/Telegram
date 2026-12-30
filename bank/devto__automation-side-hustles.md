# Automation side hustles

# Automating Your Side Hustle

I discovered that a handful of simple automations can turn a modest side project into a steady stream of extra income. Below is the exact workflow I use to run a niche affiliate site that earns commissions without daily manual effort.

## Identify the repetitive task  
The core of my side hustle is publishing product reviews that contain affiliate links. Each week I need to:
- Find the latest price and availability for a set of 20 products.
- Write a short review that includes the current price.
- Update the article with the new data.

Doing this manually takes several hours each week.  

## Build the data‑scraping script  
I wrote a Python script that:
- Uses the `requests` library to call a product‑information API.
- Parses JSON to extract price and stock status.
- Writes the values to a CSV file named `product_data.csv`.

The script runs in under two minutes on my laptop. I schedule it with a simple cron job that triggers at midnight, ensuring fresh data is always available.

## Automate the content update  
The article is a Markdown file stored in a GitHub repository. I added a second Python script that:
- Reads `product_data.csv`.
- Locates the placeholder comment `<!-- PRICE PLACEHOLDER -->` in each article file.
- Replaces the comment with the latest price using string substitution.
- Commits the changes and pushes them back to GitHub.

The script runs automatically after the data‑scraping step, so the article is updated without any manual editing.

## Publish and earn  
Once the article is updated, the affiliate network automatically records clicks and commissions. I monitor earnings through the affiliate dashboard, which shows a steady increase as the content stays current.

## Tools and numbers  
- **Python 3.11** with `requests` and `pandas`.
- **GitHub Actions** for continuous integration (optional, but useful for testing).
- **Zapier** to send a Slack notification when a new article is published.
- **Initial setup cost:** 12 hours of work.
- **Monthly earnings:** $250–$400 after the first month, depending on traffic.

## One honest limitation  
The biggest trade‑off is the upfront time investment. Building the first automation pipeline took about 12 hours, which delayed the first commission by a week. Once the system is in place, maintenance is minimal, but any change to the API or the website layout requires a quick script update.

## Scaling the idea  
If you have a different side hustle, you can adapt the same pattern:
1. Identify a repetitive manual step.
2. Write a script that fetches or processes the needed data.
3. Automate the insertion or update of the relevant file or platform.
4. Set a trigger (cron, Zapier, Make) to run the script on a schedule.

The key is to keep the workflow simple enough that the time spent building it is recouped within a few months.

By automating the data collection and content update, I free up hours each week to focus on outreach and content promotion, which directly boosts earnings. The process is repeatable, requires only a few inexpensive tools, and can be launched with minimal upfront cost.
