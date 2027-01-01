# AI tools for passive income

# Building a Semi-Passive Content Funnel with AI Tools

I run a small digital product shop. Most of my revenue comes from a single Notion template for freelancers, but I spent years writing blog posts and recording videos by hand. I rebuilt the front end of that business around AI tools so the content pipeline keeps running while I focus on product updates.

Here is the exact stack I use, what it costs, and how the pieces fit together.

## The tool stack

- **OpenAI API** for drafting long-form articles and email sequences. I use the API rather than a chat interface so I can pipe output directly into other tools.
- **Midjourney** for feature images and social thumbnails. I keep a saved style reference so the visuals look like they belong to the same brand.
- **Make.com** for automation. It watches a Notion database, triggers the AI draft, creates the image, and queues the post.
- **Notion** as the content database and editorial calendar.
- **Gumroad** for delivery and payments. It handles file hosting, tax, and email receipts without me touching a server.
- **ConvertKit** for the email list. I use it only for the welcome sequence and occasional broadcast.

Monthly tool cost runs about $45 to $60 depending on API usage.

## The workflow

**Step 1: Pick one narrow topic.**  
I do not try to cover "productivity." I cover "Notion dashboards for freelance designers." Narrow topics rank easier and convert better because the visitor knows exactly what problem is being solved.

**Step 2: Build a prompt library.**  
I keep a Notion page with master prompts. One drafts a 1,200-word article. Another turns that article into a five-email welcome sequence. A third writes three X posts and one LinkedIn post from the same article. The prompt includes my tone rules: short sentences, no bullet-point overload, one concrete example per section.

**Step 3: Generate the draft.**  
I paste a headline into the OpenAI API prompt and get a first draft in under a minute. I do not publish raw AI output. I rewrite the introduction and conclusion, inject one personal story, and check every claim. That editing pass takes about 45 minutes per article.

**Step 4: Create the visuals.**  
I run the article title through Midjourney using a saved style code. I generate four variations, pick one, and resize it for the blog header and social previews. Total time: ten minutes.

**Step 5: Automate distribution.**  
In Make.com, I set up a scenario:
1. New row added to Notion database.
2. Send title to OpenAI API.
3. Receive draft text.
4. Send title to Midjourney.
5. Receive image URL.
6. Create draft post in Notion.
7. Add subscriber to ConvertKit sequence if they opted in.

Once the scenario is active, publishing a new piece means adding one row to Notion. The draft and image wait for my approval before anything goes live.

**Step 6: Gate the best content behind a product.**  
Free articles bring traffic. At the end of each article is a link to a free Notion checklist. To download it, the visitor enters their email. The welcome sequence delivers the checklist, then introduces the paid template over five days. Gumroad delivers the template automatically after purchase.

## What the numbers look like

- Upfront setup: one weekend to wire the automation and write the master prompts.
- Ongoing maintenance: roughly 30 minutes per week to review drafts and fix any failed automation steps.
- Monthly tool cost: $45–$60.
- Revenue: the funnel has produced between $300 and $900 per month
