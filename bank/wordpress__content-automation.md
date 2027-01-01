# Content automation

# Automating WordPress Content Creation: A Practitioner's Guide

## Defining the Content Structure  
I created a custom post type called **Evergreen** in my WordPress installation. The post type includes the following taxonomies and fields:  

- **Category** – “Tutorial”, “Review”, “Analysis” (no date‑based tags)  
- **Custom fields (ACF)** – “WordCount”, “TargetKeyword”, “AuthorBio”, “FeaturedImageID”  

The structure is static; I never add new fields after the initial setup.

## Data Integration  
I maintain a Google Sheet that serves as the source of truth. The sheet contains one row per piece of content with these columns:  

| Title | Content | WordCount | TargetKeyword | AuthorBio | FeaturedImageURL |
|-------|---------|-----------|---------------|-----------|------------------|

- **Import method** – I use **WP All Import** (free version) to pull the sheet via the “Google Sheets Add‑On”.  
- **Mapping** – Each column maps to a custom field or post title. I set up 7 field mappings, and the import runs automatically via a daily cron job.  
- **Volume** – The sheet currently holds 2,300 rows, and the import processes all rows in under 5 minutes each run.

## Automation Workflow  
My automation pipeline consists of three core steps:

1. **Trigger** – A **Zapier** “Schedule” trigger fires every 6 hours.  
2. **Create Post** – The Zapier step calls the WordPress REST API (`/wp-json/wp/v2/posts`) with a JSON payload that includes the title, content, and custom field values. I configure the payload to include the `status` set to `draft`.  
3. **Publish Scheduler** – A second Zapier step monitors the draft posts and, after a 30‑minute delay, updates the `status` to `publish` using the same REST endpoint.

The entire workflow executes without manual intervention. In a typical month, the schedule trigger runs 120 times, creating an average of 150 draft posts per week.

## Post Publication  
Once a post is published, I rely on WordPress’s built‑in scheduling feature to set a future publish time. I automate this by adding a custom field `scheduled_timestamp` during draft creation; the Zapier “Schedule” step reads that timestamp and sets the post’s `schedule` parameter via the REST API. This ensures that each piece goes live at the exact time I specify, without any manual clicks.

## Tools and Metrics  
- **Zapier** – 12 separate Zaps, each handling a distinct data source or post type.  
- **WP All Import** – handles CSV/Google‑Sheet imports; I have configured 7 field mappings.  
- **Python script** – a 180‑line script that generates article outlines from a keyword list. It runs on a cheap VPS and finishes processing 30 keywords in under 2 minutes.  
- **Cost** – My monthly expenses total $45 (Zapier premium + VPS).  

Key performance numbers:  

- **Posts created per week:** 150  
- **Average word count per post:** 850 words  
- **Time from data entry to live publish:** 30 minutes (including draft creation and scheduled publishing)  

## Limitation and Trade‑off  
The most noticeable limitation is the loss of nuanced voice. The automated system can populate facts and basic structure quickly, but it cannot inherently capture brand‑specific tone or sophisticated storytelling. Consequently, I manually edit roughly 1
