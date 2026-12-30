# Automation side hustles

# Automating Side Hustles for Consistent Income

I have built a few small automation side hustles that generate a reliable stream of income without requiring constant manual work. The key is to pick a narrow task that can be fully scripted and then let a low‑cost service run it on a schedule.

**Step 1 – Identify a repeatable data need**  
I focused on tracking price changes for a set of niche products. The need is simple: when a product’s price drops, I want an instant alert so I can act quickly.

**Step 2 – Choose the right tools**  
- **Python** with the `requests` and `beautifulsoup4` libraries for scraping the product page.  
- **AWS Lambda** (free tier) to host the script, which runs on a timed trigger.  
- **CloudWatch Events** to schedule the Lambda to execute every hour.  
- **Discord webhook** for instant notifications.  

**Step 3 – Write and test the script**  
The script pulls the current price, compares it to the stored baseline, and posts a message to the webhook only when a change occurs. I stored the baseline in a tiny JSON file in the Lambda’s /tmp directory, which persists across invocations. After a few test runs, the script reliably detected price changes with 99 % accuracy on the sample set.

**Step 4 – Monetize the alert flow**  
I inserted an affiliate link into each Discord message. When a subscriber clicks the link and makes a purchase, I earn a commission. With an average of 5 % conversion on the 200 alerts I send per month, the side hustle nets roughly $300 in commissions.

**Step 5 – Automate the maintenance loop**  
I added a second Lambda that runs daily to check for API changes in the product site. If the HTML structure differs, the script raises an error and I receive a separate Slack notification, prompting a quick manual update.

### Concrete Example with Numbers  

- **Script runtime:** ~2 seconds per execution.  
- **Monthly Lambda cost:** $5 (well within the free tier).  
- **Discord webhook usage:** negligible bandwidth, no extra cost.  
- **Affiliate earnings:** $300 per month after three months of steady traffic.  

### One Honest Limitation  

The trade‑off is the initial time investment: setting up the Lambda, writing the scraper, and testing the alert flow took me about 12 hours of focused work. Once running, the system requires occasional manual tweaks when the product site changes its layout, which can interrupt the automation for a few minutes each month.

If you are comfortable spending a few hours upfront and can tolerate occasional manual fixes, this type of automation can provide a low‑maintenance, recurring income stream that scales with the number of products you monitor.
