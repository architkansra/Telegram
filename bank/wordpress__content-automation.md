# Content automation

# How I Run a Content Automation Pipeline for Niche Sites

I publish roughly 40 articles a month across three niche sites without writing most of the first drafts. My automation stack handles research, drafting, image generation, and WordPress scheduling. I step in for editing and quality control. Here is the exact system I use, the tools involved, and where it falls short.

## The Stack

I rely on four layers:

- **Airtable** for the content calendar and keyword tracking
- **Make.com** to move data between apps and trigger WordPress actions
- **An LLM API** to generate article drafts from structured prompts
- **WordPress REST API** to create posts, assign categories, and set publish dates

I keep a master keyword list in Airtable with columns for target keyword, search intent, status, and target URL slug. When I change a record status to "Ready to Draft," Make.com pulls that row, sends the keyword to the language model with a saved prompt template, and receives a draft back.

## The Workflow

**Step 1: Queue the topic.**  
I add a keyword to Airtable and select a content template—review, comparison, or how-to. Each template has a fixed outline structure: introduction, three H2 sections, a comparison table where applicable, and a conclusion with a call to action.

**Step 2: Generate the draft.**  
Make.com sends the keyword and template to the LLM API. The prompt instructs the model to write 1,200 to 1,800 words, use short paragraphs, and avoid fluff phrases. The output returns as plain text.

**Step 3: Push to WordPress.**  
Using the WordPress REST API, Make.com creates a new post with:
- Title from the keyword
- Body text from the draft
- Category and tags based on a lookup table in Airtable
- Post status set to "Pending Review"
- A scheduled publish date seven days out

**Step 4: Add a feature image.**  
A separate automation calls an image-generation API with a prompt derived from the article title. The image saves to the WordPress media library and attaches to the post.

**Step 5: Human edit.**  
I open the post in WordPress, read it once, and rewrite the introduction and conclusion in my own voice. I add two to three internal links to existing articles on the same site, insert affiliate links where relevant, and check formatting. This takes 20 to 30 minutes per post.

**Step 6: Publish.**  
I change the status to "Scheduled." WordPress handles the rest.

## Numbers That Matter

- **Volume:** 30 to 60 posts per month across my sites
- **Draft cost:** roughly $0.08 to $0.15 per 1,000 words depending on the model I use
- **My time:** about four hours per week for editing and queue management, down from roughly 30 hours when I wrote everything manually
- **Lead time:** I schedule posts at least one week ahead, which gives me a buffer to catch errors before they go live

## The Limitation

Automated drafts tend to sound generic. If I publish them untouched, the content reads like every other site in the niche and rarely earns trust or backlinks. The trade-off is speed versus originality: I save time on production, but I must spend real editing time adding personal examples, specific product details, and a distinct point of view. Without that edit step, the automation produces volume, not authority.

## What I Would Not Automate

I do not automate keyword research, final publishing decisions, or affiliate link placement. Those require judgment about whether a topic fits the site’s audience and whether a product is worth
