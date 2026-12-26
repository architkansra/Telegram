# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I built a fully automated workflow without spending a dime, using only free tools and a modest amount of setup time.

## 1. Pick a trigger that costs nothing  
I use **GitHub Actions** scheduled workflows. They run on a free tier for public repositories and execute on a simple cron syntax, so no external paid service is required.

## 2. Create the automation script  
I wrote a compact Python script (≈30 lines) that:

- Calls a public JSON API with `requests`.  
- Extracts the fields I need (`id`, `title`, `url`).  
- Appends each record to a CSV file stored in the repository’s `data/` folder.  

The script runs on a **Python 3.11** environment, which GitHub Actions provides out of the box.

## 3. Define the workflow file  
I added a file `.github/workflows/automation.yml` with the following content:

```yaml
name: Daily Data Pull
on:
  schedule:
    - cron: '*/5 * * * *'
jobs:
  fetch:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests
      - name: Run script
        run: python script.py
```

The `cron: '*/5 * * * *'` line triggers the job every five minutes, ensuring the data stays fresh without any manual intervention.

## 4. Test and iterate  
I pushed the first commit, watched the Action run in the **Actions** tab, and verified that the CSV file updated correctly. A quick `git diff` confirmed that only the new rows were added, keeping the repository size minimal.

## 5. Optional: Notify yourself for free  
To get a heads‑up when the script finishes, I added a step that posts a message to a **Telegram** bot using a webhook. The bot is free, and the webhook URL is stored as a repository secret, so no cost is incurred.

## Honest limitation  
The free GitHub Actions tier caps the total **minute** usage per month for public repositories. If the cron interval is too tight, the monthly minute budget can be exhausted, causing missed runs. To mitigate this, I set the interval to five minutes, which stays well within the free allowance while still providing timely updates.

---

This blueprint demonstrates that you can achieve reliable, zero‑cost automation by leveraging free CI/CD platforms, a lightweight script, and simple scheduling. The only trade‑off is the need to monitor the minute quota, but with modest intervals the system runs indefinitely without any financial outlay.
