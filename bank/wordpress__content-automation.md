# Content automation

# Automating WordPress Content for Evergreen Earnings

I have built a content automation pipeline that creates and publishes WordPress posts without manual typing. The system runs on a simple CSV file that I maintain in Google Sheets, and it uses WP All Import Pro together with Zapier to move data from the sheet into WordPress.

**Step 1 – Prepare the data**  
I design a spreadsheet with five columns: Title, Body, Excerpt, Featured Image URL, Category. Each row represents one post. I keep the sheet updated with evergreen topics, adding roughly 20 new rows each week. The sheet contains 1,200 rows in total, which translates to 1,200 potential posts.

**Step 2 – Export to CSV**  
From Google Sheets I download the file as a CSV (comma‑separated values). The export preserves the column order exactly as required by the import plugin.

**Step 3 – Configure WP All Import**  
I install WP All Import Pro on the WordPress site. In the plugin’s settings I create a new import mapping:
- Title → Post Title (taxonomy‑free)
- Body → Content (Rich Text)
- Excerpt → Excerpt
- Featured Image URL → Set featured image (requires the image to be hosted on the same domain or a publicly reachable URL)
- Category → Taxonomy (if categories already exist)

The mapping uses the exact field names from the CSV, so no additional transformation is needed.

**Step 4 – Trigger the import**  
I set up a Zapier workflow that runs every Monday at 02:00 UTC. The trigger is a new file added to a designated Dropbox folder. The action is a “Webhooks by Zapier” call that posts the CSV to the WP All Import REST endpoint:
```
POST https://example.com/wp-json/wp/v2/import
Headers: { "Authorization": "Bearer YOUR_TOKEN" }
Body: { "file": "BASE64_ENCODED_CSV" }
```
Zapier handles the Base64 encoding and sends the request automatically.

**Step 5 – Validate results**  
After the import finishes, I run a small Python script that queries the WP REST API for the last 100 posts and checks that the post count increased by the expected number of rows (20). If the delta is off by more than 5 %, the script emails me a warning.

**Tool stack summary**  
- Google Sheets (data source)  
- Dropbox (file drop location)  
- Zapier (workflow automation)  
- WP All Import Pro (WordPress import engine)  
- WP‑CLI (optional batch import for large volumes)  
- Python 3 with requests library (validation script)  

**Performance numbers**  
- Initial setup time: about 4 hours (installing plugins, creating the mapping, testing the Zap)  
- First full import of 1,200 rows: 2 minutes 13 seconds, using the REST endpoint  
- Ongoing maintenance: 5 minutes per week to add new rows and verify the workflow  

**Honest limitation**  
The automation removes the need for manual post creation, but it cannot replicate nuanced voice or storytelling style. Occasionally a post will feel generic, requiring a brief manual edit to inject brand personality. This trade‑off is acceptable because the time saved on bulk generation outweighs the few minutes spent on quality control.
