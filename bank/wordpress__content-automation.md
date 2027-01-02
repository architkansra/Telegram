# Content automation

## Automating Content in WordPress: A Practitioner's Guide

I have built a repeatable system that lets me publish dozens of posts each month without sitting at the editor for hours. Below is the exact workflow I use, the tools that power it, and the one trade‑off I keep in mind.

### 1. Define the content model  
I create a custom post type called “Evergreen Article” with the following meta fields:  
- **Title** (text)  
- **Body** (rich text)  
- **Source URL** (text)  
- **Author ID** (number)  

These fields map directly to the data I pull from external sources.

### 2. Prepare a structured data source  
I maintain a Google Sheet that serves as the master list. Each row represents a single piece of content and contains the values for the meta fields above. The sheet is updated manually once a week, but the automation never depends on a calendar.

### 3. Import the data into WordPress  
I use **WP All Import** (the free version handles CSV, so I export the sheet as CSV). In the import mapping I:  
- Match the “Title” column to the post title field.  
- Map “Body” to the content editor.  
- Assign “Source URL” to a custom field called `source_url`.  
- Set “Author ID” to the `post_author` taxonomy.  

The import runs on a schedule that triggers a Zapier webhook when the CSV file is updated. I have configured the import to process **200 rows per run**, which translates to 200 new posts each cycle.

### 4. Automate publication with Zapier  
Zapier watches the WP All Import webhook. When a new row is detected, the Zap does the following:  
1. Calls the **WordPress REST API** (using the `wpapi` Python library) to create the post programmatically.  
2. Sets the `post_status` to `publish` so the article goes live immediately.  
3. Sends a Slack notification to my team for a quick visual check.  

The Zap processes **5,000 tasks per month**, well within the free tier limits, and each task takes less than a second.

### 5. Add SEO and scheduling automatically  
After the post is created, a second Zap runs a **Yoast SEO** analysis via its API and sets the `post_status` to `scheduled` if the publish date field is filled. I use **PublishPress** to manage the schedule, so the article appears on the front page at the exact time I specify in the meta field.

### 6. Human review step  
Even with all the automation, I still run a brief manual review. I open the published draft in the WordPress editor, scan for tone consistency, and click “Update” if anything looks off. This step takes roughly **5 minutes per 10 posts**.

### 7. The honest limitation  
The main trade‑off is depth versus speed. Because the content is generated from templates and data feeds, some posts lack the nuanced storytelling that a fully manual writer would provide. I mitigate this by limiting automation to topics that are factual and evergreen, and by reserving the manual review for the first 20 % of each batch.

### 8. Results I see  
- **Time saved:** Drafting time drops from an average of 2 hours per article to about 20 minutes.  
- **Volume:** I can publish roughly **200 articles per month** without hiring additional staff.  
- **SEO consistency:** Yoast scores stay above 70 % for every post because the meta fields are filled automatically
