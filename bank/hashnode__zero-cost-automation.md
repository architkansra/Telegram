# Zero-cost automation

# Zero-Cost Automation: The Setup I Run for $0

I automate repetitive tasks without paying a monthly subscription. My rule is simple: if a tool charges for the feature I need, I look for an open-source alternative or a free tier that fits my volume. The result is a stack that costs nothing to run and requires almost no maintenance once it is configured.

## The automation I actually run

I have a script that checks a product pricing page every six hours. When the price changes, it sends me a message through a Telegram bot. I built it with Python, host it on GitHub Actions, and send alerts through the Telegram Bot API. Total cost: zero.

Here is a simplified version of the script:

```python
import requests
import os

def check_price():
    url = "https://example.com/product-page"
    response = requests.get(url, timeout=10)
    current_price = extract_price(response.text)  # your parsing logic here

    stored_price = os.getenv("LAST_PRICE")
    if current_price != stored_price:
        send_telegram_alert(current_price)
        os.environ["LAST_PRICE"] = current_price

def send_telegram_alert(price):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    text = f"Price changed: {price}"
    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={"chat_id": chat_id, "text": text}
    )

if __name__ == "__main__":
    check_price()
```

I schedule it with a cron expression so it runs automatically:

```
0 */6 * * *
```

That means the action triggers at minute zero of every sixth hour, every day.

## My zero-cost stack

These are the tools I rely on, with the free limits that matter to me:

- **GitHub Actions**: Up to 2,000 free minutes per month for public repositories. Enough for dozens of small checks and scripts.
- **Telegram Bot API**: Free to send messages to private chats or channels you administer.
- **n8n**: Self-hosted via Docker. When
