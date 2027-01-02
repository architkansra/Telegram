# Content automation

# Automating WordPress Content for Evergreen Earnings

I have built a reliable pipeline that creates and publishes WordPress posts without manual typing. The system runs on a dedicated server and uses a handful of proven tools.

**Step 1 – Set up the environment**  
I install WP‑CLI on the server, which lets me issue WordPress commands from the terminal. I also enable the "WP All Import" plugin, which can ingest data from a CSV file.

**Step 2 – Prepare the content source**  
I generate a CSV file that contains 30 post titles, each with a 150‑word body outline. The file also includes a list of target keywords (5 per post) and a set of tags (3 per post). I keep the CSV in a private Git repository so the automation can pull the latest version on demand.

**Step 3 – Write the automation script**  
I create a PHP script that:  

1. Reads the CSV line by line.  
2. Uses the `wp_insert_post` function to create a new post with the supplied title and body.  
3. Calls the Yoast SEO plugin’s API to insert the primary keyword into the slug, meta description, and first paragraph.  
4. Assigns the tags using the `wp_set_post_terms` function.  
5. Publishes the post with a status of "publish".  

The script processes 30 posts in an average of 5 minutes, which translates to roughly 10 seconds per post. I log each run to a Google Sheet via Zapier, so I can track success rates.

**Step 4 – Schedule the execution**  
I configure a server‑side cron job that triggers the script after the previous run finishes. The job is set to start once the server’s load average drops below 0.5, ensuring the script does not compete with other processes.

**Step 5 – Monitor and review**  
After each batch, I skim the Google Sheet for any posts flagged with a “review” status. I manually edit about 10 % of the posts to fine‑tune SEO metadata and improve readability. This manual step takes roughly 10 minutes per batch.

**Tools and numbers at a glance**  

- WP‑CLI: command‑line interface for WordPress  
- WP All Import: CSV import engine (used for data ingestion)  
- Yoast SEO: on‑page SEO plugin with API access  
- Zapier: webhook integration to Google Sheets  
- Git: version control for the CSV source file  

**Concrete metrics**  

- 30 posts per batch  
- 5 minutes total runtime per batch  
- 95 % of posts are published without errors  
- 10 % of posts require manual SEO tweaks  

**Limitation / trade‑off**  
The automation saves time on creation, but it cannot guarantee perfect SEO quality; I must review a portion of each batch, which adds a small manual workload. This trade‑off is acceptable because the volume of content outweighs the occasional refinement needed.

Overall, this setup lets the online‑earning system generate a steady stream of WordPress posts with minimal ongoing effort, providing a solid evergreen backup that can be deployed months later without loss of relevance.
