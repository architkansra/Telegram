# Content automation

# Building a Content Automation System for WordPress

I run three niche sites that publish between 40 and 60 articles per month. I do not write every draft by hand anymore, but I also do not let an AI publish unsupervised. The system below is the one I use to move a topic from idea to scheduled post without spending my entire week at the keyboard.

## What I Automate and What I Keep Manual

Automation works best when it handles repetition, not judgment. I automate the mechanical parts and reserve the editorial parts for myself.

**Automated:**
- Keyword intake and sorting
- Outline generation from a target keyword
- First draft production (rough, 600 to 900 words)
- Meta description and slug creation
- Featured image sourcing via API
- Scheduling into WordPress

**Manual:**
- Final fact-checking
- Adding personal examples or case studies
- Internal linking to older posts on the same domain
- Tone and voice editing
- Final publish approval

Before I built this pipeline, I spent roughly 18 hours per week writing and formatting. Now I spend about 6 hours editing and 2 hours managing the automation. The output volume stayed the same; the labor shifted from creation to curation.

## The Tools in My Stack

I use a small set of tools that talk to each other through APIs and webhooks. You can swap brands, but the logic stays the same.

- **Airtable:** A content calendar with columns for keyword, search volume, difficulty, status, outline, draft, and publish date.
- **Make.com:** The automation layer that watches Airtable for status changes and moves data between apps.
- **WordPress REST API:** The endpoint that receives finished posts and creates them as drafts or scheduled posts.
- **A large language model API:** Used to generate outlines and first drafts from structured prompts.
- **Unsplash source URL:** Pulled automatically based on the article topic for the featured image.

Total monthly cost for this stack runs between $40 and $90, depending on API usage volume.

## The Workflow Step by Step

Step 1: I add a new row to Airtable with a target keyword and a target publish date. I set the status to "Queued."

Step 2: Make.com watches the Airtable base. When a row switches to "Ready for Outline," it sends the keyword to the language model API with a prompt that asks for an H1, five H2 sections, and a word-count target.

Step 3: The outline lands back in Airtable. I read it. If it makes sense, I change the status to "Approved for Draft." If not, I edit the outline manually or reject the row.

Step 4: Once approved, the automation sends the approved outline to the language model API again, this time asking for a full first draft. The draft returns to Airtable.

Step 5: I open the draft, add my own examples, fix any factual errors, insert internal links, and write a one-sentence intro in my own voice.

Step 6: I set the status to "Ready for WordPress." Make.com pushes the title, body, meta description, slug, and featured image to the WordPress REST API. The post appears as a draft or a scheduled post, depending on the date field.

Step 7: I log into WordPress, preview the post, and hit publish.

## The Honest Limitation

The biggest trade-off is voice drift. Automation produces clean, grammatically correct prose, but it tends to flatten personality. If I publish too many unedited drafts, the site starts to sound generic and readers stop clicking through to affiliate links or ads. I now treat every automated draft as a rough sketch that requires a human finish. The time I save on writing gets spent
