# Zero-cost automation

# Zero-Cost Automation: A Self-Hosted Uptime Monitor That Runs for Free

I built an uptime monitor for my side projects that checks five URLs every fifteen minutes and pings me on Discord when something goes down. It costs nothing. I run it on GitHub Actions using the free minutes included with a private repository, a Python script under forty lines, and a free Discord webhook.

Here is exactly how I set it up, the numbers I work within, and the one trade-off I accept.

## The stack I use

- **GitHub Actions**: 2,000 free minutes per month on private repositories.
- **Python 3**: already installed on the GitHub-hosted runners.
- **Discord webhook**: free, no account tier required.
- **Repository**: private, so the target URLs and webhook stay out of public view.

## The math that keeps it free

A fifteen-minute interval means ninety-six checks per day. Over a thirty-day month that is 2,880 workflow runs. Each run takes roughly thirty seconds to execute the Python script and finish.

2,880 runs × 0.5 minutes = 1,440 minutes per month.

That leaves me about 560 minutes of headroom under the 2,000-minute free limit. If I ever add more sites or increase the frequency, I would hit the cap, so I keep the list short and the interval conservative.

## The Python script

I commit this as `monitor.py` in the repository root:

```python
import os
import requests

SITES = os.environ.get("MONITOR_SITES", "").split(",")
WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

def check_site(url):
    try:
        response = requests.get(url, timeout=10)
        return response.status_code == 200
    except requests.RequestException:
        return False

def send_alert(url):
    payload = {
        "content": f"🚨 Site down or unreachable: {url}"
    }
    requests.post(WEBHOOK, json=payload, timeout=10)

def main():
    down = []
    for site in SITES:
        site = site.strip()
        if not site:
            continue
        if not check_site(site):
            down.append(site)

    for site in down:
        send_alert(site)

if __name__ == "__main__":
    main()
```

I also keep a `sites.txt` file with one URL per line, but the script reads from an environment variable so I do not have to hardcode targets in the repository.

## The GitHub Actions workflow

I create `.github/workflows/uptime.yml`:

```yaml
name: Uptime Monitor

on:
  schedule:
    - cron: '*/15 * * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'

      - name: Install dependencies
        run: pip install requests

      - name: Run monitor
        env:
          MONITOR_SITES: ${{ secrets.MONITOR_SITES }}
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
        run: python monitor.py
```

I add two repository secrets under Settings > Secrets and variables > Actions:

- `MONITOR_SITES`: a comma-separated list of URLs.
- `DISCORD_WEBHOOK`: the webhook URL from a Discord channel.

Once I push the workflow file, the Actions tab shows scheduled runs. If a site returns
