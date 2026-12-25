# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that extracts data, makes decisions, and notifies stakeholders without manual oversight.  

**Data source**  
I use a Google Sheet that contains 200 rows of structured information. The sheet is accessed via the Google Sheets API, and each run reads the entire dataset in under 2 seconds.

**Trigger**  
A webhook from Make (formerly Integromat) fires whenever a new row is added. The webhook payload includes the row ID and a timestamp, and it initiates the processing script on a DigitalOcean droplet with 1 vCPU.

**Processing logic**  
The script is written in Python 3.11 and uses the `requests` library to call the OpenAI API. I limit each request to 1,500 tokens to keep costs predictable at roughly $0.0012 per run. The script parses the row data, constructs a prompt, and sends it to the model. Response time averages 800 ms, with a standard deviation of 150 ms.

**Decision storage**  
Results are stored in a PostgreSQL database hosted on AWS RDS. The instance runs on 2 vCPU and 8 GB RAM, handling up to 10,000 queries per day with latency under 100 ms. I use SQLAlchemy for ORM mapping, and each run inserts an average of 50 new records.

**Notification**  
After the model returns a decision, I format a concise summary (three bullet points) and send it to a Slack channel via the official Slack SDK webhook. Delivery time is consistently below 2 seconds, even during peak usage.

**Orchestration**  
A cron job on the same DigitalOcean droplet schedules the script to run every 5 minutes. The droplet costs $10 per month and processes an average of 30 runs per hour without any performance degradation.

**Limitation**  
The system can encounter OpenAI API rate limits during high request volume, which forces me to implement exponential backoff. In those cases, a single request may be delayed by up to 30 seconds, introducing a trade‑off between throughput and reliability. This constraint influences how many concurrent requests I allow per minute.
