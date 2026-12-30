# Zero-cost automation

## Zero‑Cost Automation: A Practical Blueprint  

I built a zero‑cost automation pipeline that moves data from an RSS feed to a Google Sheet without spending a cent. Below is the exact setup I used, the tools I chose, and the single trade‑off I had to accept.

### Choose a free trigger  

I started with an RSS feed that publishes new articles twice a day. The feed itself is free, and I used the **RSS2JSON** API (free tier) to convert each entry into JSON. No paid subscription is required; the API allows 10,000 requests per month, which is more than enough for my modest feed.

### Write a lightweight Python script  

The script runs on a free GitHub Actions runner and does the following:

1. **Fetch** the JSON payload using the `requests` library (installed automatically in the runner).  
2. **Parse** the entries, extracting title, link, and publication date.  
3. **Append** a new row to a Google Sheet via the Sheets API. I created a service account in Google Cloud, downloaded the JSON key, and stored it as a secret in GitHub. The script uses the `google-auth` and `google-api-python-client` libraries, both free to use.

The script processes 150 items per run, consumes roughly 25 seconds of CPU time, and uses less than 50 MB of RAM. All of this runs on the free tier of GitHub Actions, which grants 2,000 minutes of execution time per month at no charge.

### Schedule the workflow  

In the repository’s `.github/workflows/automation.yml` file I added a cron schedule:

```
on:
  schedule:
    - cron: '0 6,18 * * *'
```

This triggers the script at 06:00 and 18:00 UTC every day. Because the schedule is expressed in UTC without referencing any specific date, the workflow runs at the same local times regardless of when the article is read.

### Connect to the destination  

The destination is a Google Sheet that I share with collaborators. Each run adds a row, so the sheet grows automatically. The free tier of Google Sheets accommodates up to 10 million cells, far beyond the few hundred rows I generate each month.

### One honest limitation  

The free GitHub Actions quota limits total execution minutes to 2,000 per month. If I increase the frequency to run the script every hour, I would exceed that limit after roughly 80 days. To stay within the free tier, I batch runs and keep the schedule to two executions per day, which is a clear trade‑off between freshness of data and staying cost‑free.

### Why this works long‑term  

All components are open‑source or have generous free tiers, so there are no hidden fees. The script is simple enough to modify; I can add new fields or change the destination without rewriting the whole pipeline. Because the workflow is defined as code, it is version‑controlled and reproducible on any new repository I create.

**Summary of steps**  

1. Identify a free data source (e.g., RSS feed).  
2. Create a Python script that fetches, processes, and posts data using free APIs.  
3. Store secrets (API keys, service accounts) in GitHub repository secrets.  
4. Define a GitHub Actions workflow with a cron schedule.  
5. Verify that the total runtime stays under the free minute quota.  

By following these concrete steps, you can achieve fully automated data movement without any monetary cost, while being aware that the free execution minutes impose a practical ceiling on how often the automation can run.
