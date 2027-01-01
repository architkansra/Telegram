# Content automation

# How I Run Content Automation on WordPress Without Touching the Dashboard

I used to spend my evenings copying drafts into WordPress, formatting headings, and scheduling posts one by one. It was slow, repetitive, and the part of online publishing I liked least. I built a system that handles the mechanical work now. It publishes 20 to 40 articles a month across three WordPress sites, and I only log in to review and hit publish.

Here is the exact setup.

## The stack I use

- **Google Sheets**: A simple list with columns for topic, target keyword, status, and post URL.
- **Make**: The automation platform that watches the sheet and moves data between tools. Costs about $9 per month at the tier I use.
- **OpenAI API**: Writes the article draft based on a prompt I control. Roughly $0.02 to $0.05 per article depending on length.
- **WordPress REST API**: Receives the finished draft and creates a post directly in the WordPress dashboard.
- **Gmail**: Sends me a notification when a new draft is ready for review.

Total monthly tool cost stays under $20, not including the OpenAI usage, which scales with how much I publish.

## The workflow, step by step

**Step 1: Queue the topics**
I add a row to the Google Sheet. The row contains a working title, a primary keyword, and a short brief describing the angle I want. I set the status column to "Pending."

**Step 2: Trigger the automation**
Make checks the sheet every 15 minutes. When it finds a row marked "Pending," it grabs the title, keyword, and brief.

**Step 3: Generate the draft**
Make sends the data to the OpenAI API with a prompt I wrote once and saved as a template. The prompt asks for a 800- to 1,200-word article, H2 headings, short paragraphs, and a conclusion. It returns the text in HTML format so it pastes cleanly into WordPress.

**Step 4: Create the WordPress post**
Make sends an authenticated POST request to the WordPress REST API endpoint `/wp/v2/posts`. It sets the post status to "draft," not "publish," so nothing goes live without my approval. The response includes the post ID and edit URL.

**Step 5: Update the sheet and notify me**
Make writes the WordPress post URL back into the sheet, changes the status to "Ready for review," and emails me the link.

**Step 6: My review**
I open the draft in WordPress, read it once, fix any awkward phrasing, add internal links to older posts, and set a featured image. Then I publish or schedule it.

## What this actually produces

A single batch run takes about three minutes of setup time on my end and produces a draft that needs 10 to 15 minutes of editing. Without automation, writing and uploading that same article would take me 60 to 90 minutes. Over a month, that saves roughly 15 to 20 hours of mechanical work.

I use this mostly for informational content and list-style posts. I do not use it for personal stories, opinion pieces, or anything requiring original reporting, because the model cannot do those things.

## The honest limitation

The biggest trade-off is that automation removes the typing, not the judgment. Every draft still needs a human pass for tone, accuracy, and formatting. If you skip the review and publish raw AI output directly to your site, you risk thin content, factual errors, and a voice that sounds identical to every other automated site. I treat the machine as a first-draft writer, not a publisher.

If you want to replicate this, start with one WordPress site and one
