# Automation side hustles

# Automating My Side Hustle: A Step‑by‑Step Blueprint

I discovered a way to automate a side hustle that now generates passive income while I focus on my main job. The core of the hustle is gathering product price data from an e‑commerce site, analyzing it, and delivering a weekly report that feeds an affiliate marketing funnel.

## 1. Pinpoint the repetitive work  
The most time‑consuming part was manually copying product titles and prices from the website’s listing page, then pasting them into a spreadsheet and writing a short analysis. I estimated this took about 4 hours each week.

## 2. Choose the tooling stack  
- **Python 3.11** for the script – simple, readable, and widely supported.  
- **Requests** and **BeautifulSoup** for HTML parsing – no headless browser needed because the data is loaded via static HTML.  
- **Pandas** to clean and aggregate the data.  
- **DigitalOcean Droplet** (1 vCPU, 1 GB RAM) at $5 per month to host the script.  
- **cron** (or DigitalOcean Scheduler) to trigger the script every 24 hours.  
- **Gmail API** to email the report, or a **Slack webhook** for instant notification.

## 3. Build the scraper  
The script is roughly 30 lines of code:

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://example.com/category"
resp = requests.get(url)
soup = BeautifulSoup(resp.text, "html.parser")
items = []
for row in soup.select("div.product"):
    title = row.select_one("h2").text.strip()
    price = float(row.select_one("span.price").text.replace("$", ""))
    items.append({"title": title, "price": price})

df = pd.DataFrame(items)
df.to_csv("/data/prices.csv", index=False)
```

The script runs in under 2 minutes on the droplet, consumes minimal CPU, and writes a CSV file that the next step will process.

## 4. Automate delivery  
A cron entry runs the script, then a secondary Python routine reads the CSV, calculates average price movement, and formats a short markdown email. The email is sent via the Gmail API with a subject line “Weekly Product Price Report”. The same content can be posted to a Slack channel using a webhook, giving me instant visibility.

## 5. Monetization  
The report is attached to an affiliate link list I maintain on a niche blog. Each week, subscribers click the links, and I earn a commission on sales. The automated pipeline delivers the report without any manual effort, turning the side hustle into a true passive income stream.

## 6. Honest limitation / trade‑off  
The biggest trade‑off is maintenance: the script can break when the target website changes its HTML structure. A quick inspection of the selector values and a brief update to the code restores functionality, but it requires occasional attention. This means the automation is not fully “set‑and‑forget”; I must allocate a few minutes each month for a health check.

## 7. Results  
After the initial setup, the system has generated $250 in revenue, with a net profit of $180 after the $5 server cost. The time saved is roughly 4 hours per week, which I now spend on content creation and scaling other income streams.

---

This blueprint shows that a modest amount of code, a cheap virtual server, and a simple scheduler can turn repetitive manual work into a reliable, income‑producing side hustle. The process is repeatable, and the same pattern
