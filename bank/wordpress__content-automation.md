# Content automation

## Automating Content Creation for WordPress

I have built a workflow that turns raw data into WordPress posts without manual copy‑pasting. The core tools are Google Sheets, Zapier, the WordPress REST API, and a small Python script that runs on a local machine via WP‑CLI.

1. Prepare the data source – a Google Sheet with three columns: title, body, and a list of tags. Each row represents a single post and I keep the sheet under 200 entries to stay within API rate limits.

2. Set up a Zapier automation – a “New Spreadsheet Row” trigger fires when a row is added or edited. The action is a “Webhooks by Zapier” request that sends a POST to `https://yourdomain.com/wp-json/wp/v2/posts`. The JSON payload maps the sheet columns to the WordPress fields: `title` to `title.rendered`, `content` to `content.raw`, and `tags` to the `category` taxonomy. I include an API key in the header to authenticate.

3. Validate and publish – the Python script runs nightly via a cron job. It pulls the latest 50 posts from the site using WP‑CLI (`wp post list --post_type=post --format=ids`), checks that each imported post has a unique slug, and runs a quick syntax check on the body using the `readability` library. If any issues are found, the script logs them to a file and pauses the import.

4. Optimize for SEO – I added the Yoast SEO plugin and configured it to auto‑populate the focus keyword from the title column. The plugin’s bulk editor is used once per month to review meta descriptions generated from the first 150 characters of the body.

**Concrete numbers:**  
- 3 columns in the sheet  
- 200 rows maximum per sheet  
- 50 posts imported per night  
- 15 minutes to configure the Zapier workflow  
- 2‑hour initial script development  

**Honest limitation:** The automation relies on clean, well‑structured source data; messy cells or missing tags cause duplicate slugs and formatting errors, which require manual correction. Balancing speed with data quality is the main trade‑off.
