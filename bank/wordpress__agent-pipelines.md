# Agent pipelines

# Agent Pipelines

I design agent pipelines for an automated online‑earning system that extracts, processes, and publishes content to WordPress. The pipeline consists of three stages: ingestion, transformation, and publishing.

**Ingestion**  
I pull raw articles from a source API using a Python script with the `requests` library. The script sets a timeout of 15 seconds and retries twice on failure. Each article’s ID, title, and URL are stored in a SQLite database along with the start timestamp.

**Transformation**  
The transformation stage runs the articles through a lightweight Python function. First, `BeautifulSoup` strips all HTML tags. Next, I calculate the primary keyword density (targeting a 1 %–2 % range) and apply a rule‑based rewrite to keep the reading level at 8th grade. Logging records the word count, keyword density, and processing time in seconds for each article.

**Publishing**  
Publishing uses the WordPress REST API via the `wp-cli` command. I specify the target blog URL, the API token, and set the post status to draft. After a brief manual approval step, the draft is published automatically. The final log entry captures the published URL and the total time from ingestion to live status.

**Infrastructure**  
Each stage runs inside a Docker container built from `python:3.11‑slim`. I allocate 2 GB of RAM and limit CPU usage to one core per container to avoid over‑loading the server. The containers are orchestrated with a simple cron job that triggers the pipeline every hour.

**Throughput**  
The pipeline processes an average of 120 articles per hour, which translates to roughly 2,880 articles per day when run continuously.

**Limitation**  
The rule‑based rewrite step cannot adapt to nuanced style changes, so occasional awkward phrasing appears in posts that discuss specialized topics. I mitigate this by adding a manual review step for those articles, which adds about 30 seconds of extra time per post but improves overall quality.

**Trade‑off**  
There is a clear trade‑off between speed and accuracy. Tightening the timeout and reducing retries speeds up ingestion but raises the chance of failed pulls, while a more exhaustive rewrite improves text quality but lengthens processing time. Balancing these factors determines the optimal performance of the pipeline.
