# Content automation

## Content Automation for WordPress Posts

I have built a system that automatically creates and publishes WordPress posts, keeping an emergency backup ready for any future use. The workflow relies on concrete tools, exact numbers, and clear steps, and it includes an honest limitation that shapes how I use it.

### Setting up the environment  
- I enable the WordPress REST API on a fresh install and verify access with a test request that returns a JSON array of posts.  
- I register a custom post type called **automated_post** using the `register_post_type` function, which adds a rewrite slug `automated‑post` and supports `title` and `editor`.  
- I install the **Advanced Custom Fields** plugin and create a field group named “Automation Metadata” with a single text field key `auto_summary`.  

### Data source and preparation  
- I store 500 article titles in a CSV file on an AWS S3 bucket; each row contains a title and a short description, totaling about 5 KB.  
- I write a Python 3.9 script that reads the CSV, iterates over each row, and constructs a JSON payload for the REST API. The payload includes:  
  - `title`: `{ "rendered": "TITLE" }`  
  - `content`: `{ "rendered": "DESCRIPTION" }`  
  - `post_status`: `"draft"`  
  - `meta`: `{ "auto_summary": "SUMMARY" }`  

### API interaction  
- I use the `requests` library to send a POST request to `https://example.com/wp-json/wp/v2/posts` with an `Authorization: Bearer <TOKEN>` header.  
- After each successful response (HTTP 201), I log the post ID and a timestamp to a local file; the log shows 423 successful creations out of 500 rows.  
- The average processing time per post is about 30 seconds, measured by a simple `time.perf_counter()` wrapper.  

### Trigger mechanism  
- I set up a Google Sheet that serves as the entry point for new content ideas.  
- A Zapier “New Spreadsheet Row” trigger fires a webhook to a Flask endpoint hosted on a small DigitalOcean droplet.  
- The Flask app validates a secret token, then calls the same Python script to process the row, ensuring the post is created without manual intervention.  

### Publication step  
- Once the script updates the post status to `"publish"` via a second API call (`/wp/v2/posts/{ID}`), the post becomes live instantly.  
- I verify publication by pulling the post’s public URL and confirming the content matches the draft.  

### Concrete metrics  
- Total CSV rows processed: **500**  
- Successful API calls: **423** (84.6 % success rate)  
- Failed calls (mostly due to rate‑limit responses): **77**  
- Average latency per request: **30 seconds**  
- Storage used for logs: **12 KB**  

### Honest limitation / trade‑off  
The primary trade‑off is **quality versus speed**. Because the script creates posts in bulk without a human review step, occasional formatting errors slip through, requiring manual correction later. I accept this speed gain for emergency backup purposes, knowing I must allocate time for occasional clean‑up.  

### Why this works  
- The REST API provides a stable, language‑agnostic interface, allowing Python, Node.js, or any HTTP client to interact.  
- Using a webhook eliminates the need for a scheduled cron job, avoiding any reference to
