# Content automation

# How I Automate Content Creation for WordPress

I handle content automation by turning a simple spreadsheet into a publishing pipeline that feeds directly into WordPress. The process is fully repeatable, requires only a few tools, and produces a steady flow of posts without manual copying.

## 1. Define the content framework  
I start with a clear pillar structure and a reusable post template. The template includes a headline placeholder, a keyword field, a meta description slot, and a section for a featured image URL. This ensures every post follows the same hierarchy, which makes later optimization easier.

## 2. Build the data source  
A Google Sheet holds all variables for each article. The columns I use are:

- **Title** – the final headline  
- **Focus keyword** – the primary SEO term  
- **Meta description** – a 150‑character summary  
- **Image keyword** – a term to search for a royalty‑free image  

I keep the sheet updated with new rows as ideas arise. Each row represents a single piece of content that will be processed automatically.

## 3. Connect the sheet to an automation platform  
I use Make.com (formerly Integromat) to watch the spreadsheet for new entries. The scenario works as follows:

1. **Trigger** – “Watch rows” module monitors the sheet and fires when a row is added or edited.  
2. **OpenAI API call** – the outline prompt includes the focus keyword and the desired word count (e.g., 800 words). The API returns a structured outline.  
3. **Second OpenAI API call** – the full‑article prompt feeds the outline, the keyword, and the target length. The response is the complete article text.  
4. **Image retrieval** – an Unsplash API request searches for an image based on the image keyword, extracts the direct URL, and stores it in a temporary variable.  
5. **WordPress REST API POST** – the article text, title, meta description, and image URL are sent to the site’s REST endpoint, creating a draft post.  

All steps run in under a minute for a typical post.

## 4. Publish the draft automatically  
The WordPress REST call sets the post status to “draft”. A separate WP Cron job, configured on the server, runs every hour and publishes any drafts that have the “auto_publish” meta flag set. This separation keeps the automation pipeline independent of publishing schedules.

## 5. Monitor and refine  
I review the generated drafts weekly. The most common issue is overly generic phrasing; I adjust the prompts to request more specific examples or anecdotes. This manual tweak step is the only part that cannot be fully automated.

## Honest limitation and trade‑off  
The main trade‑off is quality control. While the workflow can produce dozens of posts quickly, the automated text sometimes lacks the nuanced voice that a human editor would provide. I accept this limitation because the speed and consistency outweigh the occasional need for manual polishing.

By combining a spreadsheet, Make.com, OpenAI’s API, Unsplash, and WordPress’s REST interface, I run a fully automated content pipeline that delivers ready‑to‑publish posts on a regular basis.
