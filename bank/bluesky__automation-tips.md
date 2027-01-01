# Automation tips

# Automating Bluesky Posts for an Online‑Earning System  

I have built a reliable pipeline that creates and publishes Bluesky posts automatically, letting the earnings platform focus on content performance instead of manual typing. Below is the step‑by‑step workflow I use, with the tools, numbers, and a realistic trade‑off I’ve learned to accept.

---

## 1. Define the Content Template  

- **Structure**: I use a fixed markdown template that includes a headline, a short paragraph, a call‑to‑action button link, and a hashtag block.  
- **Word count**: I cap each post at **120 words** to keep the message concise and avoid truncation.  
- **Variables**: I replace placeholders like `{title}` and `{url}` with dynamic values from a spreadsheet.  

## 2. Gather Data  

- **Source**: A Google Sheet that stores the headline, body text, and destination URL for each post.  
- **Rows**: I keep **300 rows** in the sheet; each row represents one publishable post.  

## 3. Script the Automation  

- **Language**: Python 3.11.  
- **Libraries**:  
  - `requests` for synchronous API calls.  
  - `httpx` for asynchronous batch posting.  
  - `pandas` to read the Google Sheet via the `gspread` API.  
- **Authentication**: I store the Bluesky API token in an environment variable called `BLUESKY_TOKEN`. The script reads it with `os.getenv`.  

### Core Steps in the Script  

1. **Load the sheet** with `pandas.read_csv` after exporting it as CSV.  
2. **Iterate** through the rows in chunks of **500** to stay within API rate limits.  
3. **For each chunk**:  
   - Build the markdown string by filling the template.  
   - Send a POST request to `https://api.bluesky.app/post/create` with the `Content-Type: application/json` header and the token in the `Authorization` header.  
   - Pause **5 seconds** between individual calls to avoid hitting the 10‑requests‑per‑second ceiling.  
4. **Log** each attempt to a local `post_log.csv` with columns: `row_id`, `status`, `response_code`.  

## 4. Scheduling  

- I trigger the script via a simple cron‑like task on a modest VPS.  
- The task runs **when the queue reaches 100 pending rows**, ensuring the system only processes new content after a short accumulation period.  

## 5. Monitoring & Alerts  

- I set up a lightweight Prometheus exporter that watches the `post_log.csv` for rows marked `failed`.  
- If any failure exceeds **2 %** of the batch, I receive an email alert with the problematic row IDs.  

## 6. Honest Limitation  

The biggest trade‑off is **API rate‑limit compliance**. To keep the process fast, I must batch posts and insert a 5‑second delay, which adds roughly **45 minutes** to a full‑sheet run. If I skip the delay, the API rejects a portion of the requests, causing missed posts and a lower earnings total. Balancing speed against reliability is the key compromise I accept.  

---  

By following these concrete steps—template definition, data collection, Python scripting, chunked posting with timed pauses, and simple monitoring—I keep the Bluesky publishing workflow smooth, repeatable, and ready for months‑ahead publication without any date‑specific language.
