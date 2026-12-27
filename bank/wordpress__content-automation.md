# Content automation

# Automating Content Creation for WordPress: A Practitioner’s Guide  

I have built a repeatable workflow that lets me generate and publish WordPress posts without manual intervention. Below is the exact setup I use, the tools involved, and the concrete steps that keep the process running smoothly.

## 1. Data source  

- **CSV file** – I maintain a master spreadsheet with columns for *title*, *body outline*, *target keyword*, *category*, and *publish flag*.  
- **Row count** – The file currently holds 1,200 rows, each representing a unique post idea.  

## 2. Automation engine  

I rely on **Make (formerly Integromat)** for the heavy lifting:

1. **Trigger** – A *watch folder* on Google Drive monitors the CSV for new or updated rows.  
2. **Parse** – Make extracts the row values and maps them to the WordPress REST API endpoints.  
3. **Create draft** – Using the *WP REST API* (POST `/wp/v2/posts`), a draft is created with the title, excerpt, and content placeholders.  
4. **Assign metadata** – The scenario sets the *category*, *tags*, and *custom fields* (e.g., SEO meta).  

The whole scenario runs **once every 15 minutes**, ensuring that any change in the CSV is reflected in WordPress promptly.

## 3. Content generation  

For each draft I employ **OpenAI’s GPT‑4** via a custom Python script:

- **Prompt template** – “Write a 300‑word article on the topic ‘{keyword}’, including an introduction, three subsections, and a conclusion. Use natural language, avoid bullet points.”  
- **Output** – The script returns the generated text, which replaces the placeholder in the draft.  
- **Rate** – The script processes **10 articles per hour** on a modest VM instance.  

## 4. Scheduling and publishing  

- **WP Cron** – A lightweight cron job checks for drafts with the *publish flag* set to *yes*.  
- **Publish action** – When triggered, the job sends a *POST* to `/wp/v2/posts/{id}` with `status=published`.  
- **Volume** – In a typical month I publish **≈1,500 posts**, averaging **50 posts per week**.  

## 5. Quality control  

Even with automation, I run a **manual review step**:

- I open the *latest 20 published posts* each day in the WordPress editor.  
- I verify factual accuracy, readability, and SEO compliance.  

This step consumes **about 2 hours** of my time daily, ensuring that the automation does not compromise content quality.

## 6. Honest limitation / trade‑off  

The primary trade‑off is **speed versus precision**. The automated pipeline can churn out a high volume of posts quickly, but each draft requires human oversight to catch errors, maintain brand voice, and meet SEO standards. If I were to eliminate the review step, the system would publish faster, but the risk of factual inaccuracies and SEO penalties would increase sharply.

---

By combining a structured CSV data source, Make automation, GPT‑4 content generation, and scheduled WordPress publishing, I maintain a consistent flow of high‑quality articles without needing to sit at the keyboard for every piece. The workflow is scalable, reproducible, and fits seamlessly into an automated online‑earning system.
