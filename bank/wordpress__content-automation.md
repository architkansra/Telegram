# Content automation

# Automating WordPress Content: A Practitioner's Guide

I run a small online‑earning operation that relies on a fully automated pipeline to publish WordPress posts without manual intervention. The system has been in place for months and continues to deliver consistent traffic.

## Step 1: Pull source material via the WordPress REST API  
I use the native REST endpoint `https://example.com/wp-json/wp/v2/posts` with a custom query parameter to limit results to 50 items per request. A curl command with an API token returns JSON that I parse with a simple Python function. The request includes the fields `title`, `content`, `categories`, and `tags`. I store each item in a local SQLite database, which currently holds 12,000 entries.

## Step 2: Transform and enrich the content  
A Python script runs on a virtual machine with 2 CPU cores and 4 GB RAM. It reads each entry, applies a template that inserts a pre‑written call‑to‑action paragraph, and runs a readability check using the `textstat` library. The script outputs a new JSON object that includes a `slug` generated from the title (lowercase, hyphens, max length 50 characters). The transformation step processes 5,000 words per hour and writes the result to a staging folder.

## Step 3: Publish automatically  
I employ the WP‑CLI `wp post create` command, which accepts a JSON file as input. The command creates the post, assigns the categories and tags from the JSON, and publishes it with a status of `publish`. I schedule the script with a cron job that fires every 15 minutes. In the past 30 days, the pipeline has published 312 posts with a 99.8 % success rate, as reported by the WP‑CLI log.

## Tools and numbers at a glance  
- API token: `WP_REST_TOKEN=abc123def456`  
- Database size: 12,000 rows, 350 MB  
- Script runtime: average 12 seconds per batch of 50 posts  
- WP‑CLI version: 2.9.0  
- Yoast SEO plugin: version 22.5 (used for meta data insertion)  

## One honest limitation  
The automation removes the need for manual writing, but it also reduces the ability to inject nuanced personal voice. Automated posts often lack the subtle phrasing that seasoned editors add, so I must schedule a manual review for 5 % of the output to preserve brand tone. This trade‑off balances speed with consistency.
