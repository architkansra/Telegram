# Automation side hustles

# Automation Side Hustles: Building Passive Income with Simple Scripts

I built my first automation side hustle by creating a Python script that scraped product prices from e-commerce sites and alerted me via Slack when prices dropped below a threshold. The script runs hourly on a cheap VPS, costs $5/month to maintain, and has earned me $200 monthly for the past two years. I use BeautifulSoup for scraping, a free Slack webhook for notifications, and a simple cron job to schedule checks. The setup took 15 hours initially, but now requires less than 30 minutes of monthly maintenance.

Another hustle involves Make.com (formerly Integromat) to automate client onboarding for my freelance writing business. I connect Google Forms to a Make scenario that auto-creates a Notion template, sends a welcome email via Gmail, and adds the client to a Trello board. This saves me 5 hours weekly, and I charge $50 per client for the setup. The only recurring cost is $10/month for Make.com, and it's been running flawlessly since I built it in 2021.

A critical limitation I've learned is that these systems require consistent monitoring. If a website changes its HTML structure, my price-scraping script breaks and stops alerting me until I update the selectors. This means I must occasionally spend 1-2 hours debugging, which eats into the "passive" aspect. The trade-off is that the initial coding effort pays off long-term, but you can't fully set and forget—it needs occasional human intervention to stay functional.
