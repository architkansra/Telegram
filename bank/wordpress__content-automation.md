# Content automation

# Automating Content Creation for WordPress: A Practical Guide

I have built a repeatable workflow that lets me keep my WordPress blog fresh without spending hours each day on writing and publishing. Below is the exact setup I use, the tools that power it, and the concrete steps I follow.

## 1. Define the Content Pipeline  

- **Topic bucket**: I maintain a Google Sheet with 150 evergreen topic ideas, each tagged with a primary keyword.  
- **Outline generator**: I feed each title into OpenAI’s API, which returns a structured outline (H2 headings, bullet points).  
- **Draft creation**: A Python script runs on a free‑tier AWS Lambda function. It pulls the outline, adds a 300‑word introductory paragraph, and writes the draft to a Google Doc.  

## 2. Connect the Automation  

- **Zapier**: I set three Zaps:  
  1. *Trigger*: New row added to the Google Sheet (when I approve a topic).  
  2. *Action*: Start the Lambda function via a webhook, passing the topic ID.  
  3. *Action*: When the Lambda finishes, it updates the Google Sheet with a “Ready for WordPress” flag and posts a comment on the corresponding draft in WordPress.  

- **WordPress REST API**: The Zapier step uses the REST endpoint to create a new post with the draft content, assigns the SEO title, and sets the status to “Scheduled”.  

## 3. Schedule and Publish  

- **Cron job**: I configure a daily cron on the same Lambda to run a check at 02:00 UTC. If a post is flagged “Ready”, it changes the status to “Scheduled” for a specific time (e.g., 09:00 UTC).  
- **WordPress scheduler**: The platform publishes the post automatically at the scheduled time.  

## 4. Monitoring and Review  

- **Metrics**: I track the number of posts published per week (average 5) and the average time from topic approval to live publication (approximately 4 hours).  
- **Quality check**: Once a week I review the scheduled posts in the WordPress dashboard, making minor edits for tone or keyword density.  

## 5. Honest Limitation  

The biggest trade‑off is reduced flexibility: automated drafts often lack the nuanced voice I aim for, so I must spend additional time manually polishing each post. This extra editing step offsets some of the time saved by the automation itself.  

---

**Summary of Tools and Numbers**  

- Google Sheet: 150 topics, 5‑minute approval time per row  
- OpenAI API: 1 outline per topic, 30‑second response time  
- AWS Lambda (free tier): 1 GB‑hour per month, handles 30 drafts weekly  
- Zapier: 3 Zaps, 1,000 tasks per month (within free tier)  
- WordPress REST API: 5 posts scheduled per week  

By keeping the process quantifiable and tool‑agnostic, I can maintain a steady flow of content while preserving the ability to adapt the strategy whenever needed.
