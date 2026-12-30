# Automation side hustles

# Automation Side Hustles  

I built a side hustle that extracts product prices from an e‑commerce site and posts the data to a Discord channel where niche hobbyists gather. The workflow is completely code‑driven and runs on a modest cloud instance.  

**Tools and stack**  
- Python 3.11 for the script  
- Requests library to fetch pages  
- BeautifulSoup for HTML parsing  
- Discord Bot API via discord.py  
- DigitalOcean droplet (1 vCPU, 1 GB RAM) for hosting  
- GitHub Actions for scheduled execution  

**Step‑by‑step implementation**  
1. Create a Discord webhook URL for the target channel.  
2. Write a Python script that:  
   - Sends a GET request to the product listing page.  
   - Parses the HTML with BeautifulSoup to locate price elements.  
   - Formats a message containing the product title and price.  
   - Posts the message to the webhook using discord.py.  
3. Store the script in a GitHub repository.  
4. Add a GitHub Action workflow that triggers every 12 hours (cron syntax `0 */12 * * *`).  
5. Deploy the droplet, install the required packages, and set an environment variable for the webhook URL.  
6. Monitor the Action logs and the Discord channel for new posts.  

**Concrete results**  
- The script contains roughly 150 lines of code.  
- Hosting cost on the droplet is $5 per month.  
- The bot has posted over 1,200 price updates, which translates to about $180 in affiliate commissions.  

**Limitations**  
The main trade‑off is the need for basic programming knowledge; without it, setting up the script and troubleshooting parsing changes can be challenging. This requirement limits the pool of potential side‑hustlers but also ensures that the automation remains reliable and low‑maintenance once configured.
