# Content automation

# Automated Content Creation for WordPress  

I build a repeatable system that turns a handful of inputs into published WordPress posts without manual writing each time. The workflow lives entirely within tools I control, and it scales with the number of topics I need to cover.

**Step 1 – Collect topic ideas**  
I maintain a Google Sheet with three columns: title, keyword, and brief outline. Each row represents a single post concept. I add roughly 20 rows per cycle, which gives me enough variety to keep the blog fresh while staying focused on a narrow niche.

**Step 2 – Pull data for each topic**  
A short Python script reads the sheet via the Google Sheets API, queries a content‑data API for relevant statistics, and writes a JSON file for each topic. The script uses the requests library and the google‑api‑python‑client package, and it runs on a cheap virtual private server that costs about $5 per month.

**Step 3 – Generate a draft**  
I use a Jinja2 template that takes the JSON data and fills placeholders for the title, heading hierarchy, and a short introductory paragraph. The template also inserts a call‑to‑action block that I customize manually later. The output is a plain‑text markdown file ready for upload.

**Step 4 – Publish to WordPress**  
My WordPress site is configured with the WP REST API enabled. A second Python script reads each markdown file, converts it to HTML using the markdown library, and posts it through the REST endpoint. I set the post_status to draft initially, then run a WP Cron job that publishes all drafts after a short review window. The cron runs every 6 hours, ensuring new content goes live without manual intervention.

**Step 5 – Optimize for SEO**  
After the draft is published, I trigger a Yoast SEO API call that updates the meta description, focus keyword, and readability score based on the generated content. This step adds roughly 30 seconds of processing time per post.

**Step 6 – Review and tweak**  
Before a post goes live, I skim the draft in the WordPress editor. I make minor edits to tone or add a personal anecdote, then change the status to publish. This manual checkpoint catches nuances that the automation cannot infer.

**One honest limitation**  
The trade‑off is that the system can miss subtle brand voice cues; automated phrasing sometimes feels generic, requiring me to spend extra time polishing each post. I accept this because the speed gain outweighs the occasional need for manual refinement.

Overall, the automation pipeline lets me produce a steady stream of posts while keeping my workload manageable. By relying on concrete tools, repeatable steps, and a clear review process, the system remains effective regardless of when it is read.
