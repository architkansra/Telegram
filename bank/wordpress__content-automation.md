# Content automation

# Automating Content Creation for WordPress

I have built a system that publishes articles on WordPress without manual input. The core of the workflow runs on a combination of Make (formerly Integromat) and the WP REST API, with data stored in Google Sheets. Below is the exact process I follow, including the tools, numbers, and steps that keep the pipeline moving.

## 1. Data collection

- I create a master sheet with three columns: title, keyword, word count.  
- Each row represents a single piece of content. Over a recent period I have added roughly 250 rows, showing steady demand.  
- The sheet is updated via a simple Google Form that my team uses to propose new topics.

## 2. Trigger automation

- A Make scenario watches the Google Sheet for new rows.  
- When a row is added, the scenario fires a webhook that calls a custom WordPress REST endpoint I built with PHP.  
- The endpoint receives the title, keyword, and word count, then returns a post ID.

## 3. Content generation

- The webhook triggers a Zapier step that calls the OpenAI API (gpt‑3.5‑turbo) with a prompt that includes the keyword and desired word count.  
- I set the temperature to 0.7 to balance creativity and consistency.  
- The API response is limited to a maximum of 1500 tokens, which translates to roughly 800‑900 words for most posts.

## 4. Post creation in WordPress

- A second Zapier step uses the WP All Import plugin’s REST interface to create a new post.  
- I map the API response to the post title, content, and custom fields (e.g., SEO meta description).  
- The plugin automatically assigns the post to the “Automated” category and sets the status to “Draft”.

## 5. Human review and publishing

- I receive a Slack notification with a link to the draft.  
- I spend about 10‑15 minutes per article reviewing the AI‑generated text, adding personal anecdotes, and verifying keyword placement.  
- Once approved, I change the status to “Published” with a single click.

## 6. Metrics and scaling

- The entire pipeline processes an average of 8 posts per week.  
- Manual writing time drops from roughly 2 hours per article to under 20 minutes, a reduction of about 40 %.  
- I have scaled the system to handle up to 15 concurrent posts without additional personnel.

## Honest limitation

Automation excels at producing volume, but it cannot replicate nuanced storytelling or deep industry expertise. Complex topics often require extensive manual editing, which creates a trade‑off between speed and depth. Balancing these aspects is essential for maintaining quality.
