# Content automation

# How I Automate Content Production Without Losing Quality

I used to spend Sunday nights copying drafts from Google Docs into WordPress, formatting headlines, and scheduling posts one by one. It was tedious, and it meant I was editing when I should have been planning. I built a content automation system to remove the manual labor while keeping a human editor in the loop.

Here is the exact setup I use, the tools I rely on, and the trade-off I accept.

## The stack I run

I use five core pieces of software:

1. **Google Sheets** as the content database. Each row is one article. Columns track the topic, target keyword, outline status, draft status, and final review status.
2. **Make** (a no-code automation platform) as the connector between apps. You can use Zapier if you prefer; the logic is the same.
3. **An AI writing assistant** for first drafts. I paste the outline into the tool, set a tone constraint, and generate a rough draft of roughly 800 to 1,200 words.
4. **Grammarly** for a first-pass grammar and readability check.
5. **WordPress** as the publishing endpoint, using the REST API to push posts directly from Make.

## My weekly workflow

I produce eight articles per month across three sites. The entire system runs on a repeatable loop.

**Step 1: Log the idea**
I add a row to the Google Sheet with the topic and target keyword. I do not write the full article yet. I only capture the working title and the primary search intent.

**Step 2: Build the outline**
I open the row and write a five-point outline in a notes column. Each point is a subheading I want the draft to cover. I include one internal link target and one external source URL per article.

**Step 3: Generate the draft**
I send the outline to the AI writing assistant with this instruction: "Write a 1,000-word article based on this outline. Use a direct, practitioner tone. Include the internal link and external source where they fit naturally." I copy the output into a Google Doc.

**Step 4: Human edit**
I read the draft aloud and make three specific checks:
- Does the introduction state the problem in the first two sentences?
- Are there at least two short paragraphs under each subheading?
- Did the AI invent any statistics or links? I delete anything I cannot verify.

This edit takes me twenty minutes per article.

**Step 5: Push to WordPress**
When the status in Google Sheets changes to "Ready," Make triggers. It pulls the title, body text, and featured image URL from the sheet and creates a new post in WordPress as a draft. I log into WordPress, set the category and tags, and hit publish.

## What this saves me

Before automation, producing eight articles took me roughly six hours of copying, pasting, and formatting. Now I spend about ninety minutes on oversight and editing for the same volume. The writing still takes time, but the mechanical work is gone.

## The honest limitation

Automation amplifies whatever you feed it. If my outline is weak or my keyword research is off, the system publishes mediocre articles faster than I could by hand. I still have to do the thinking up front; the tools only handle the execution.
