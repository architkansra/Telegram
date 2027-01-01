# Content automation

# My Content Automation Stack for Niche Sites

I run three niche sites that publish informational content. Two years ago, I was writing every article by hand and hitting a ceiling at about eight posts per month. I built an automation pipeline that handles the repetitive parts—drafting, formatting, image sourcing, and publishing—while I keep the editing and strategy in-house.

Here is the exact setup I use, the tools I pay for, and the steps I follow every week.

## The tools in my stack

- **Google Sheets**: My content database. One row per article with columns for keyword, search intent, outline, draft status, target word count, and publish date.
- **Make.com**: The automation glue that watches the sheet and triggers the next step when I change a status to "Ready to Draft."
- **OpenAI API**: Generates the first draft from the outline I provide. I do not use the chat interface; I use the API directly so the output lands in my document without extra formatting.
- **WordPress REST API**: Receives the finished draft and creates the post as a draft in my site.
- **Unsplash API**: Pulls a free, relevant image based on the article keyword and sets it as the featured image.
- **Grammarly**: Runs a final check before I hit schedule.

Monthly tool costs run between $40 and $70 depending on API usage.

## The weekly workflow

I work in batches. Everything below happens on Monday morning and takes me about three hours.

**Step 1: Fill the queue**
I open the Google Sheet and add 10 to 15 rows. For each row I write:
- Primary keyword
- Secondary keyword
- Target audience
- H2 outline (5 to 8 headings)
- Word count target (usually 1,200 to 1,800 words)

I never skip the outline. The automation only works if the prompt has a structure to follow.

**Step 2: Generate drafts**
I change the status column to "Ready to Draft." Make.com watches for that change, sends the outline and keyword to the OpenAI API, and receives a draft back. The draft gets saved to a Google Doc folder labeled "Automation Drafts."

I review each draft immediately. I delete generic introductions, replace vague statements with specific examples, and cut any repetitive transitions. A typical draft needs about 15 minutes of editing before it is publishable.

**Step 3: Add media**
Once I approve the text, I run a second Make.com scenario. It queries the Unsplash API using the primary keyword, downloads the top result, and uploads it to WordPress as the featured image. If no good image exists, I skip this step and add one manually later.

**Step 4: Publish to WordPress**
The scenario sends the edited text and image to the WordPress REST API. It creates a post in "Draft" status, assigns the correct category, and adds the primary keyword as a tag. I open the post in the WordPress editor, add internal links to two or three older articles, set the publish date, and schedule it.

**Step 5: Interlinking**
After a post goes live, I add links from it to related older posts. I do this manually because automated interlinking often connects irrelevant pages and looks obvious to readers.

## What the numbers look like

Across the three sites, I publish 40 to 60 articles per month. My hands-on time is roughly four hours per week, mostly spent editing drafts and adding internal links. The cost per published article, including tools and API calls, averages about $1.20.

Traffic from these automated articles tends to accumulate slowly. I do not expect a post to perform in its first week. Most of my search traffic arrives three to six
