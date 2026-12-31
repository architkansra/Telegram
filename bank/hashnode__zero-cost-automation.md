# Zero-cost automation

# Zero-Cost Automation: Running Scheduled Workflows Without a Budget

I automate repetitive tasks using only tools that cost nothing. I have a script that checks a product page every six hours and sends me an email when the price drops below $45. It runs on a retired laptop I already owned. There are no SaaS subscriptions, no cloud credits, and no credit card required.

## The stack I use

My zero-cost stack is boring on purpose. Boring tools do not disappear overnight, and they do not require a credit card to sign up.

- **Hardware**: an old laptop running Linux. It sits on a shelf and draws about 15 watts.
- **Language**: Python 3, which comes preinstalled on most Linux distributions.
- **Scheduling**: `cron`, the built-in job scheduler on Linux and macOS.
- **HTTP requests**: the `requests` library, installed with `pip`.
- **Parsing**: `BeautifulSoup` from `bs4`, also installed with `pip`.
- **Email**: `smtplib` from Python's standard library, sending through a free SMTP relay with an app-specific password.
- **Version control**: Git and a private GitHub repository, so I can track changes to my scripts and redeploy them if the laptop dies.

Everything listed here is either open source or has a permanent free tier that does not expire after a trial period.

## A concrete example: price monitoring

Here is the exact workflow I run. The script fetches a product page, looks for a specific HTML element containing the price, converts that text to a number, and sends an email if the number is below my threshold.

```python
import smtplib
import requests
from bs4 import BeautifulSoup
from email.message import EmailMessage

URL = "https://example-store.com/product/12345"
TARGET_PRICE = 45.00
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}

def check_price():
    response = requests.get(URL, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    price_element = soup.select_one(".product-price")

    if price_element is None:
        print("Could not find price element. Site structure may have changed.")
        return

    price_text = price_element.get_text(strip=True).replace("$", "").replace(",", "")
    current_price = float(price_text)

    print(f"Current price: ${current_price:.2f}")

    if current_price <= TARGET_PRICE:
        send_alert(current_price)

def send_alert(price):
    msg = EmailMessage()
    msg["From"] = "your-email@gmail.com"
    msg["To"] = "your-email@gmail.com"
    msg["Subject"] = f"Price dropped to ${price:.2f}"
    msg.set_content(f"The item is now ${price:.2f}, which is at or below your target of ${TARGET_PRICE:.2f}.\n\n{URL}")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("your-email@gmail.com", "YOUR_APP_PASSWORD")
        smtp.send_message(msg)

if __name__ == "__main__":
    check_price()
```

I install the dependencies once:

```bash
pip install requests beautifulsoup4
```

Then I schedule it with `cron` by running `crontab -e` and adding this line:

```
0 */6 * * * /usr/bin/python3 /home/user/automation/price_check.py >> /home/user/automation/cron.log 2>&1
```

This runs
