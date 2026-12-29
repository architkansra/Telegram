# AI tools for passive income

# AI Tools for Passive Income

I discovered a set of AI tools that let me automate small revenue streams without constant supervision. The system runs on a modest cloud instance and a few scripts that handle data extraction, model inference, and content distribution.

**Step 1 – Set up a low‑cost compute node**  
I rent a $5‑per‑month virtual server (DigitalOcean droplet) with 1 GB RAM. The OS is Ubuntu 22.04, and I enable SSH key authentication for secure access.

**Step 2 – Install the core tools**  
On the server I run the following commands:  
```bash
sudo apt update && sudo apt install -y python3-pip git
pip3 install pandas requests numpy scikit-learn
git clone https://github.com/karpathy/llama.cpp
cd llama.cpp && make
```
These packages provide data handling, HTTP requests, numerical computing, and a lightweight LLM runtime.

**Step 3 – Create a data‑scraping script**  
I write a Python script (scrape.py) that uses the `requests` library to pull product titles and prices from a public e‑commerce API. The script stores results in a SQLite database (products.db) and adds a column for an AI‑generated recommendation score (0‑100) computed by a tiny transformer model loaded from the `llama.cpp` library.

**Step 4 – Automate the pipeline**  
A cron job runs the script every 12 hours:  
```bash
0 */12 * * * /usr/bin/python3 /home/ubuntu/scrape.py >> /home/ubuntu/scrape.log 2>&1
```
The script also triggers a Flask endpoint that serves the latest recommendations as JSON.

**Step 5 – Monetize via affiliate links**  
I embed the JSON output in a static HTML page hosted on a cheap shared‑hosting plan ($3 per year). Each recommendation includes an affiliate tag (e.g., `?ref=12345`). When a visitor clicks a link and completes a purchase, the affiliate network credits my account. In the first month the page generated roughly $200 in commissions.

**Step 6 – Scale with additional AI services**  
I also experiment with a text‑generation API (priced per 1 000 tokens). By feeding the scraped product data into the API, I produce SEO‑optimized blog posts that attract organic traffic. After three months the combined affiliate and ad revenue reached about $500, while the monthly cloud cost stayed under $10.

**Tool list**  
- DigitalOcean droplet ($5/month)  
- Ubuntu 22.04 LTS  
- Python 3.10, pandas, requests, SQLite  
- llama.cpp (quantized LLM)  
- Flask (web server)  
- Affiliate network (e.g., Amazon Associates)  
- Text‑generation API (pay‑per‑use)

**Honest limitation**  
The trade‑off is the upfront technical work: setting up the server, writing the scripts, and obtaining affiliate approvals can take several evenings for a beginner. Once the pipeline is live, maintenance is minimal, but any change in the affiliate program’s API or in the scraping target may require quick updates. This initial effort is the main barrier for those without basic coding experience.
