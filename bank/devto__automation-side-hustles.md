# Automation side hustles

# Automating Your Side Hustle Income

I discovered that a handful of repetitive tasks can be turned into a steady side income with automation. The first step is to list every chore that takes at least 30 minutes and repeats often. I started with copying data from a CSV file into a Google Sheet and then updating a dashboard.

## 1. Identify the right task
I looked for a process that consumes time but requires no creativity, such as pulling daily sales numbers from a Shopify store and appending them to a master spreadsheet. The task I chose takes about 45 minutes each day if done manually.

## 2. Choose a platform
I evaluated three options: Zapier, Make (formerly Integromat), and a custom Python script using pandas. Zapier offered the fastest setup with a visual interface, while Make provided more granular control for multi‑step workflows. The Python route required installing libraries and writing code, which added complexity but gave full ownership.

## 3. Build the workflow
Using Zapier, I created a “Zap” that triggers when a new order webhook arrives from Shopify. The action adds a row to a Google Sheet, then calls a Google Apps Script to format the data and refresh a Looker Studio dashboard. The entire sequence runs in under two minutes, freeing me from the manual copy‑paste step.

If you prefer code, a simple Python script can be scheduled with cron on a cheap VPS. The script reads the CSV, writes to a SQLite database, and pushes the latest total to a Slack channel via a webhook. This approach costs virtually nothing beyond the VPS fee.

## 4. Test and iterate
I ran the Zap for three days and compared the numbers in the sheet with the manual totals. The automated version matched the manual figures exactly, confirming reliability. I then added a filter to skip orders under $10, reducing clutter in the dashboard.

## 5. Scale the side hustle
Once the core workflow was stable, I duplicated the Zap for two additional stores, each with its own webhook. The combined process now updates three dashboards automatically, generating an extra $600 per month with less than five hours of weekly oversight.

## Honest limitation
The biggest trade‑off is the initial learning curve; setting up a reliable workflow can take dozens of hours before it runs smoothly, and any change in the source application may require re‑configuring the Zap or script. This upfront investment can be a barrier for beginners.

## Tools and numbers at a glance
- Zapier free tier: 100 tasks per month, sufficient for a single store.
- Make paid plan: $10 per month for unlimited scenarios.
- Python script runtime: 2 minutes per execution, using 0.5 GB RAM.
- Time spent weekly: 3–5 hours for monitoring and minor tweaks.
- Monthly side‑hustle earnings: $600 (subject to traffic variations).

By focusing on repeatable tasks, selecting the right automation platform, and allocating a modest amount of time for setup, you can create a side hustle that scales without constant manual effort. The key is to keep the workflow simple enough to maintain, while accepting that the initial configuration requires patience and a willingness to learn the chosen toolset.
