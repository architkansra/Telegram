# Automation tips

# Automating Online Earnings: A Practitioner’s Guide

I have built a reliable automation pipeline for my online‑earning side hustle, and I share the exact steps that keep it running smoothly.

**1. Define the workflow**  
I break the process into three core stages: data collection, processing, and distribution. Each stage has a dedicated script that communicates via a lightweight message queue.

**2. Data collection**  
- I use a Python script with the `requests` library to pull data from the target API in batches of 100 records.  
- The script respects the API’s rate limit by inserting a 0.5‑second pause between each batch.  
- Collected JSON objects are written to a CSV file in the `/data/incoming` directory.

**3. Processing**  
- A second Python script, run by a cron job, reads the CSV files, cleans the data with `pandas`, and stores the cleaned rows in a PostgreSQL table named `earnings_raw`.  
- The script processes roughly 5,000 rows per hour, which matches my expected volume without overwhelming the database.

**4. Distribution**  
- After processing, a third script formats the results into Mastodon posts using the `mastodon.py` client.  
- Each post includes a unique identifier and a link to the original data source, ensuring transparency.  
- The script posts to my account at a steady interval of 15 minutes, preventing rate‑limit issues.

**5. Monitoring and alerts**  
- I configure a Slack webhook that receives a message whenever a script exits with a non‑zero status code.  
- The message includes the script name, the error traceback, and the timestamp of the failure, allowing me to address issues promptly.

**6. One honest limitation**  
The automation excels at repetitive, rule‑based tasks, but it cannot interpret nuanced context or subjective judgment. Occasionally, a post will contain outdated information that requires manual review before publishing, which adds a small amount of overhead.

**7. Tools and numbers at a glance**  
- Python 3.11, `requests`, `pandas`, `psycopg2`  
- CSV files, PostgreSQL, Slack webhook, `mastodon.py` client  
- Batch size: 100 records; pause: 0.5 s; post interval: 15 min; processing rate: ~5,000 rows/hr  

By following these concrete steps and using the listed tools, I keep my online‑earning system operational with minimal manual intervention, while being aware that occasional human oversight remains necessary.
