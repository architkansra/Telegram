# Content automation

# Automating Content Creation for WordPress Sites

I run a small online‑earning system that relies on WordPress for publishing. My workflow starts with defining three content pillars: how‑to guides, product reviews, and industry tips.

I create eight article outlines in a single session using a Google Sheet template. Each outline follows a fixed structure: title, intro paragraph, three sub‑headings, and a conclusion. I then copy the outline into a WordPress draft using the **WP All Import** plugin, which maps the sheet columns to custom fields.

To automate publishing, I set up a **Zapier** zap that triggers when a new row is added to the sheet. The zap does the following steps:

1. Pulls the draft ID from the custom field.
2. Calls the **WordPress REST API** to update the post status to “publish”.
3. Sends a formatted social media message to **Buffer**, which schedules the post for the chosen platform.

The entire chain runs without manual intervention, allowing me to publish ten pieces of content each cycle.

I use **Yoast SEO** version 22.5 to generate meta titles and descriptions automatically from the article body. The plugin’s bulk editor lets me apply the same SEO rules to all drafts at once, saving roughly fifteen minutes per batch.

**Limitation and trade‑off**: The automation speeds up quantity, but the generated text can lack depth. I spend about ten minutes per piece editing for nuance, which reduces the net time saved but ensures quality.

All tools mentioned have free tiers that cover my current needs, and the workflow scales by adding more rows to the sheet or additional zaps for new clients. This system delivers consistent output while keeping my workload manageable.
