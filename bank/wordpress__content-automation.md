# Content automation

# Automating WordPress Content  

I manage a WordPress site that publishes multiple articles each cycle. My workflow relies on a handful of tools that handle the heavy lifting while keeping the process transparent.  

**Step 1 – Capture ideas**  
I maintain a Google Sheet with three columns: title, keyword, and brief outline. Each row represents a single piece of content. The sheet contains 15 rows per cycle, and I update it whenever a new concept arises.  

**Step 2 – Generate drafts**  
Using a Python script that pulls the sheet via the Google Sheets API, I feed each row into a templated outline in Notion. The template includes a headline placeholder, a two‑sentence hook, and three bullet points for the main sections. The script writes the completed drafts back to a private Notion page. In a typical cycle I produce 12 drafts, each taking an average of 4 minutes to assemble.  

**Step 3 – Connect to WordPress**  
Zapier links the Notion page to my WordPress site. When a draft is marked “ready” in Notion, the Zap creates a new post in WordPress, populates the title, inserts the draft body, and assigns the appropriate categories. I have set up four Zaps that handle different post types (how‑to, list, review, and interview). Each Zap runs automatically, eliminating manual data entry.  

**Step 4 – Optimize SEO**  
After the post is created, Yoast SEO evaluates the content and suggests improvements. I run the Yoast analysis on each draft, then adjust the meta description and focus keyword manually. The analysis score averages 78 out of 100 across the drafts.  

**Step 5 – Publish**  
WordPress’s built‑in scheduler is configured to publish each post automatically after a brief review. I set the status to “scheduled” and the system handles the rest. In one cycle I have 12 scheduled posts, each with a unique featured image sourced from a royalty‑free library.  

**Concrete numbers and tools**  
- Google Sheet: 15 rows per cycle, updated manually  
- Python script: 12 drafts generated, 4 minutes per draft  
- Notion: 12 drafts stored, tagged with status “ready” or “needs review”  
- Zapier: 4 Zaps, each triggering a post creation  
- Yoast SEO: average score 78/100, 12 analyses per cycle  
- WordPress scheduler: 12 posts scheduled, each with a unique featured image  

**Limitation**  
The main trade‑off is that the automation can miss nuanced tone or brand voice subtleties. While the system ensures consistent formatting and SEO basics, I still need to review each draft manually to preserve the specific voice that my audience expects. This extra review step adds roughly 10 minutes per draft, which balances the time saved on data entry.  

By keeping the process modular and tool‑specific, I can scale the volume of content without sacrificing quality, and the system remains functional regardless of when the backup is consulted.
