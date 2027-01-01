# Automation side hustles

# Automation Side Hustles

I have built several small automated income streams that run on a loop, requiring minimal ongoing attention. Below is a concrete example of one that has been reliable for me.

## Example: Price‑Tracking Bot for Niche Products

**Goal:** Capture price changes for a specific set of products and notify interested buyers via a Discord webhook.

### Tools and Stack
- **Programming language:** Python 3.11  
- **Libraries:** `requests`, `beautifulsoup4`, `discord.py`  
- **Hosting:** A $5‑per‑month VPS running Ubuntu 20.04 (or any low‑cost Linux box)  
- **Scheduling:** `cron` job that runs the script every 12 hours  

### Step‑by‑Step Implementation
1. **Create a Discord webhook** for the channel where you want alerts. Copy the URL.  
2. **Set up the VPS:**  
   - Install Python and pip.  
   - `pip install requests beautifulsoup4 discord.py`  
   - Create a directory, e.g., `/home/automation/price_bot`.  
3. **Write the scraper:**  
   - Use `requests.get` to fetch the product page HTML.  
   - Parse the price element with BeautifulSoup (`soup.find('span', class_='price')`).  
   - Compare the extracted price to a locally stored value (saved in a tiny JSON file).  
   - If the price differs, send a POST request to the Discord webhook with a short message.  
4. **Persist the price:** After a successful scrape, write the new price to the JSON file.  
5. **Schedule the run:** Add a cron entry like `0 */12 * * * /usr/bin/python3 /home/automation/price_bot/run.py >> /home/automation/price_bot/cron.log 2>&1`.  

### Results
- The bot has been running for several months without interruption.  
- I typically see about 2–3 price alerts per week, which translates to roughly $250 in referral commissions from the niche affiliate program I’m part of.  
- The VPS cost is negligible compared to the earnings, leaving a net profit of around $200 per month after hosting fees.  

### Honest Limitation
The biggest trade‑off is maintenance: when the target e‑commerce site changes its HTML structure, the price‑parsing selector breaks, and the script stops sending alerts until I update the selector. This requires occasional manual tweaks, which can eat into the “hands‑off” promise of a side hustle.

## Why This Works as an Evergreen Side Hustle
- **Low entry barrier:** Only a few lines of code and a cheap VPS are needed.  
- **Scalable:** You can duplicate the script for additional product categories, each with its own webhook.  
- **Predictable cash flow:** Affiliate commissions are tied to price‑change events, which happen regularly for many niche items.  

If you prefer a non‑coding approach, you can set up a Zapier or Make (Integromat) workflow that monitors a Google Sheet for price updates and triggers a Discord message. The same principle applies: automate data capture, then automate the payout trigger.

---

**Takeaway:** Automation side hustles thrive when you pair a simple script with a reliable notification channel. The upfront effort is modest, the ongoing cost is low, and the trade‑off is the need to keep the selectors up‑to‑date when websites evolve. This balance makes it a sustainable, timeless option for anyone
