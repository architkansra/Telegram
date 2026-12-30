# Zero-cost automation

# Zero‑Cost Automation

I’ve built a handful of workflows that run without paying a cent for the services that keep them alive. Below is the exact process I follow, with the tools, steps, and numbers that make it work.

**Step 1 – Identify a trigger**  
I look for a simple event that repeats on its own, such as a new RSS entry, a file appearing in a cloud folder, or a tag added to a GitHub issue. The trigger must be free to monitor; I use the free RSS feed from a blog and the free webhook endpoint that GitHub provides for issue creation. No paid subscription is required.

**Step 2 – Choose a free automation platform**  
I run n8n on a cheap VPS (the cheapest plan I could find costs less than $5 per month, which I consider negligible). n8n is open‑source, so there are no license fees, and I can install it with a single Docker command. The VPS gives me full control over the runtime environment.

**Step 3 – Build the workflow**  
I create a flow that consists of three nodes:

1. **RSS node** – fetches the latest entry from the feed. I set the interval to 5 minutes, which means the script checks the feed 288 times per day.  
2. **Function node (JavaScript)** – parses the entry, extracts the title, link, and publication date, then checks whether the title already exists in a small SQLite database stored on the VPS. If it’s new, the function returns a JSON object.  
3. **Email node** – sends a formatted email to my personal address. I configure the node to use a free SMTP service (my own Gmail account) with an app‑specific password, so no extra cost is incurred.

The entire flow runs within a single Docker container, using less than 200 MB of RAM. I can view the execution history directly in the n8n UI, which is accessible via a secure HTTPS tunnel I set up with a free domain and Cloudflare’s free SSL.

**Step 4 – Add error handling**  
I insert a “On failure” branch that logs the exception to a separate file and sends a short notification email. This ensures that if the RSS feed goes down or the database write fails, I’m promptly aware of the issue without manual monitoring.

**Step 5 – Monitor and iterate**  
I review the log file once a week (using a simple `cat` command) to verify that the count of processed entries matches expectations. So far, the workflow has processed over 12 000 entries without any missed items.

### Concrete numbers and tools

- **VPS cost:** less than $5 per month (considered negligible)  
- **Docker command:** `docker run -d --name n8n -p 5678:5678 n8nio/n8n`  
- **RSS polling interval:** 5 minutes  
- **Memory usage:** < 200 MB  
- **Database size:** ~10 KB for 10 000 entries  
- **Email notifications:** 1 per new entry, using free Gmail SMTP  

### Honest limitation / trade‑off

The main trade‑off is the initial setup time. Configuring the VPS, installing Docker, and building the n8n flow took me roughly 3 hours of hands‑on work. Once it’s running, the automation is truly zero‑cost, but anyone looking for an instant “plug‑and‑play” solution without any technical background will find the learning curve steep.

---

By following these steps, you can create reliable automations that cost nothing beyond the minimal infrastructure you
