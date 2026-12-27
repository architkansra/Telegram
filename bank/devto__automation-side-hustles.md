# Automation side hustles

# Automating Your Side Hustle

I have built a modest automation side hustle that runs a Python scraper to pull product prices from a popular e‑commerce site and posts profitable deals to a Discord channel where I share them with a small community of resellers.

**Step 1 – Set up a lightweight environment**  
I create a virtual environment on a $5 per month DigitalOcean droplet. Inside the environment I install the following packages: `requests`, `beautifulsoup4`, `pandas`, `schedule`, and `discord.py`. The total installation takes less than two minutes.

**Step 2 – Write the scraper function**  
The core function opens a product listing page with `requests`, parses the HTML with BeautifulSoup, extracts the price and title, and stores the data in a pandas DataFrame. I limit the scraper to 200 pages per hour to stay within the site’s rate limits, which translates to roughly 30 seconds per page on average.

**Step 3 – Detect profitable margins**  
After collecting a batch of 50 items, I compute the margin using a simple rule: purchase price × 1.4 must be lower than the listed price. If the margin exceeds 40 %, the row is flagged as “high‑value”. This filtering step reduces noise and improves the relevance of the posted deals.

**Step 4 – Post to Discord**  
I create a Discord webhook URL and use `discord.py` to send a concise message that includes the product title, price, and a direct link. The message format is: `**{title}** – ${price} (margin: {margin}%) – {link}`. The bot posts once per hour, ensuring the channel stays fresh without spamming.

**Step 5 – Schedule the job**  
I employ the `schedule` library to trigger the scraper at 08:00 and 16:00 server time (the exact hour is irrelevant, only the interval matters). The script runs continuously in the background, and I monitor its logs with `systemd` to catch any failures.

**Step 6 – Track earnings**  
Each successful post that results in a sale generates a commission of $2 to $5, depending on the product category. With an average of 15 high‑value posts per week, I consistently earn around $150 per week, which amounts to roughly $600 per month after expenses.

**Limitation and trade‑off**  
The main trade‑off is the reliance on the target website’s HTML structure; any change in the page layout breaks the scraper and requires manual adjustments. I accept this because the automation saves me several hours of manual price checking each week, but it does mean I must allocate occasional time to maintain the script.

Overall, this automation side hustle demonstrates how a small script, a cheap server, and a few well‑chosen tools can generate a reliable supplemental income without requiring constant manual effort.
