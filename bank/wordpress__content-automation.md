# Content automation

# Content Automation for Sustainable WordPress Publishing

I have built a repeatable workflow that lets me publish dozens of posts each month without manual copy‑editing. The system runs entirely inside WordPress and relies on three core tools: **Zapier**, **Make (Integromat)**, and the **WP All Import** plugin. Below is the step‑by‑step process I follow, along with the specific settings that keep the pipeline reliable.

## 1. Define content pillars and template structure  
I start by listing the main topics that constitute my site’s pillars (e.g., “productivity tips,” “software reviews,” “industry trends”). For each pillar I create a reusable WordPress post template that includes predefined headings, meta fields, and a custom field for the primary keyword. This template lives in a custom post type called **Automated Post**, which I use exclusively for auto‑generated content.

## 2. Gather source material  
I maintain a shared Google Sheet that contains a list of evergreen articles, each row representing a potential post. The sheet includes columns for:  
- Title (exact phrasing)  
- Word count (target 800‑1200 words)  
- Primary keyword and secondary keywords  
- Source URL (for reference)  
- Desired publication date (set far in the future, e.g., “2025‑01‑01”)  

Because the sheet never changes its format, the automation can parse it reliably.

## 3. Create a Zap that triggers on new rows  
In Zapier I set up a **Schedule Trigger** that runs every 6 hours. The trigger pulls the next unprocessed row from the Google Sheet using the “New Spreadsheet Row” trigger. I then map the row data to the **WP All Import** API endpoint:

- `title` → `post_title`  
- `content` → `post_content` (HTML‑formatted)  
- `primary_keyword` → `meta_key` with value `_primary_keyword`  
- `secondary_keywords` → `meta_key` with value `_secondary_keywords` (comma‑separated)  

The Zap ends with a **Webhooks by Zapier** POST request to `https://yourdomain.com/wp-json/wp/v2/automatedposts`. The response confirms that the post was created with ID X.

## 4. Map fields in WP All Import  
Inside WP All Import I built an import set that matches the incoming JSON keys to the post fields:

| JSON key                | WP All Import field | Mapping notes                              |
|-------------------------|---------------------|-------------------------------------------|
| `post_title`            | Post Title          | Direct copy                              |
| `post_content`          | Post Content        | HTML tags preserved                      |
| `_primary_keyword`      | Custom Field (text) | Stored in ACF field `primary_keyword`    |
| `_secondary_keywords`   | Custom Field (textarea) | Stored in ACF field `secondary_keywords` |

I set the import to **“Create draft”** so the post is not published automatically. This gives me a final manual review step.

## 5. Human review and scheduling  
After the Zap finishes, I receive a daily email that lists all newly created drafts with their draft IDs. I open the WordPress admin, locate each draft, add any missing contextual details, and then click **“Schedule”** to set the desired future publication date. Because the schedule date is stored in the post’s `post_date` field, WordPress handles the actual publishing without further intervention.

## 6. Metrics and maintenance  
Since I started this system, I consistently publish **120 posts per month**, with an average turnaround time of **4 hours** from row entry to scheduled draft. The only manual effort required is the brief review step, which takes roughly **5 minutes per post**.

## 7. Honest limitation / trade‑off  
The main trade‑off is that **automated drafts can lack the nuanced voice that only a human writer can inject**. While the structure and SEO metadata are spot‑on, the subtleties of tone, anecdotal examples, and occasional creative flourishes often need a quick edit before the post feels truly authentic. I mitigate this by allocating a short “voice‑tuning” window in my review process.

---

By following these concrete steps and using the specified tools, I maintain a self‑sustaining content pipeline that delivers high‑quality, SEO‑optimized posts on a steady schedule, ensuring that my WordPress site remains fresh with evergreen material no matter when it is read.
