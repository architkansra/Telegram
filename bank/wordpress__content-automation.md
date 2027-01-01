# Content automation

# Automating WordPress Content for Evergreen Backup

I built a system that creates and publishes WordPress posts without manual effort, keeping a reliable backup for an online‑earning platform. The workflow is fully repeatable and can run indefinitely.

**Tools and numbers I use**

- **Python 3.11** for the scripting layer.  
- **WP REST API** to push content directly to WordPress.  
- **Airtable** as the data source; each record holds a title, a 300‑word body, and a set of tags.  
- **Zapier** to trigger the script when a new row appears in Airtable.  
- **cron** on a low‑cost VPS to run the script every 12 hours.  

**Step‑by‑step process**

1. **Create a post template** in a Google Doc. The template includes placeholders for title, body, and three SEO‑friendly tags.  
2. **Populate Airtable** with rows that follow the template. Each row contains a 300‑word body, a concise title, and exactly three tags. I keep the body length consistent to maintain readability.  
3. **Set up a Zapier trigger** that fires when a new row is added to Airtable. The zap calls a Python function via a webhook.  
4. **Python script actions**  
   - Read the new Airtable record.  
   - Replace placeholders in the Google Doc template with the actual values.  
   - Use the `requests` library to send a POST request to the WP REST API, including the authentication token.  
   - Verify the response status code; if it is 201, the post is live; otherwise, the script logs the error to a local file.  
5. **Monitoring** – the cron job writes a short status report to a Slack channel, indicating how many posts were processed in the last run.

**Concrete metrics**

- The script processes **10 rows per run**.  
- Each run takes **under 2 minutes** on the VPS.  
- I can maintain a steady output of **30 posts per week** without any manual intervention.

**Honest limitation**

The main trade‑off is that automated posts may lack the subtle brand voice and deep expertise that a human writer can inject. While the system guarantees volume and consistency, it requires periodic manual review to align tone and ensure nuance, especially for topics that demand specialized knowledge.
