# Content automation

# How I Automate WordPress Content for Niche Sites

I run several niche WordPress sites that earn through affiliate links and display ads. I used to write every post by hand, which meant spending most of my week in the editor instead of growing the sites. I built a content automation pipeline that handles topic queuing, first-draft generation, formatting, and publishing. I still review every piece before it goes live, but the system handles the bulk of the production work.

Here is the exact setup I use.

## 1. The Topic Queue

I keep a master list in Airtable. Each row has these fields:

- Target keyword
- Primary affiliate product or offer
- Target word count
- Status (Queued, Drafting, Review, Published)
- Publish date

When I find a keyword with low competition and a product that pays a recurring commission, I add it to the queue with a status of Queued. I never start a draft without a keyword and a monetization path attached.

## 2. Outline Generation

Before I generate a full article, I create an outline. I send the target keyword to a large language model via API with this instruction:

"Create a detailed blog outline for the keyword [KEYWORD]. Include an H1 title, an introduction hook, six to eight H2 sections, and a conclusion. For each H2, list two to three bullet points of what the section should cover. Output in Markdown."

I copy the outline into the Airtable record and change the status to Drafting. This step takes about three minutes per article.

## 3. First Draft Production

Once the outline is approved, I run a second API call. I paste the full outline into the prompt and ask for a complete article. Key settings I use:

- Temperature: 0.7
- Maximum tokens: 4,000
- Format: Markdown
- Word count target: 1,200 to 1,800 words

I instruct the model to:

- Write in a practical, first-person voice
- Include one concrete example or step-by-step list per major section
- Avoid generic introductions like "In today's digital world"
- End with a summary and a natural call to action related to the affiliate product

The API returns a Markdown file. Total token cost is usually under $0.50 per article.

## 4. Formatting and Internal Links

I paste the Markdown into a local editor and do three things:

1. Add H2 and H3 tags where missing.
2. Insert two to three internal links to older posts on the same site.
3. Add image placeholders with descriptive alt text. I source images from Unsplash or generate them in Canva, then upload manually to the WordPress media library.

I do not publish raw AI output. The draft always needs a human pass for fact-checking, tone, and link placement.

## 5. Publishing to WordPress

I use Make.com to move content from Airtable to WordPress. The scenario runs like this:

- Trigger: Airtable record status changes to "Review"
- Action 1: Convert Markdown to HTML
- Action 2: Create a WordPress post via the REST API with status set to Draft
- Action 3: Send me a Slack notification with the post preview link

I log into WordPress, review the draft, set the category and tags, upload the featured image, and click Publish. The entire handoff from Airtable to live site takes under ten minutes once I am in the editor.

## 6. Distribution

After publishing, I use a separate automation to share the post. Make.com watches for new WordPress posts in the Publish category and sends the title and link to my social media accounts. I write the social captions manually in advance and store them in a Google Sheet, so
