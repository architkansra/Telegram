# Automation side hustles

# Automating My Side Hustle: A Practical Guide

I discovered that a small Python script could turn a repetitive browsing task into a reliable income stream. The core of my side hustle is a price‑monitoring bot that scrapes product listings from an e‑commerce site, compares them to a master spreadsheet, and alerts me when a price drop exceeds a set threshold. I automate the entire flow with the following tools and steps:

**1. Choose a niche with recurring price changes**  
I focused on a category where prices fluctuate daily, such as niche electronics accessories. The market size is large enough to generate multiple sales leads.

**2. Write a scraper**  
I used Python 3.11 with the `requests` library for static pages and `Selenium` for dynamic content. The script logs in, navigates to the product grid, extracts the title, price, and stock status, and writes the data to a JSON file. I stored the script in a GitHub repository for version control.

**3. Persist data in a structured format**  
All scraped records are appended to a Google Sheet via the Google Sheets API. The sheet contains columns for timestamp, product ID, price, and stock flag. This central location lets me query trends without pulling the data repeatedly.

**4. Set up alert logic**  
A separate Python process reads the sheet every 15 minutes (using a simple cron‑style scheduler on a low‑cost VPS). It calculates the price change since the last check and triggers a Discord webhook if the drop is greater than 5 %. The Discord channel notifies me instantly, and a Zapier zap forwards the same message to a Telegram bot for mobile alerts.

**5. Monetize the insight**  
When a price drop meets the threshold, I automatically list the product on a niche marketplace using the marketplace’s API. The listing includes a pre‑written description and a link back to my Discord channel, where interested buyers can contact me. Each successful sale yields a commission of $8–$12, and I typically close three to five deals per week.

**Tools and numbers at a glance**  
- Python 3.11, requests, Selenium  
- GitHub for code repository  
- Google Sheets API (free tier)  
- Discord webhook, Zapier (free plan)  
- VPS (DigitalOcean droplet, $5/month)  
- Initial development time: roughly 40 hours spread over several weeks  
- Monthly revenue: $250–$350 after the first two months  

**One honest limitation**  
The biggest trade‑off is the upfront development time; the script required dozens of hours of debugging before it ran reliably, and no revenue was generated during that period. This delay means the side hustle is not a quick cash source, but the steady automation once live provides a predictable stream with minimal ongoing effort.

By abstracting the repetitive browsing into a repeatable script, I turned a manual chore into a scalable income source. The same pattern — identify a repetitive task, automate with a language you know, store results in a cloud‑based sheet, and trigger alerts or actions — can be adapted to many other niches. The key is to keep the code simple, the data structure clear, and the alert channel immediate, so you can act on opportunities the moment they appear.
