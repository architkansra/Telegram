# Content automation

# How I Automate Content Publishing Without Losing Quality

I publish between eight and twelve pieces of content each month across three different websites. Doing that manually used to eat up my entire weekend. I built a content automation system that handles the mechanical work so I only write and approve.

Here is the exact setup I run, the tools I use, and where it still requires human judgment.

## The stack

I use four main tools, none of which require custom code.

- **Airtable**: My content database and calendar. I keep one base with four tables: Ideas, Drafts, Scheduled, and Published.
- **Google Docs**: Where I write the actual draft. Each Airtable record links to one Doc.
- **Make**: The automation engine that moves data between Airtable, Google Docs, and WordPress. I use it because it handles multi-step logic better than simpler tools.
- **WordPress**: The publishing endpoint. Each site has its own Make scenario.

I pay roughly $30 per month total for the paid tiers of these services. That is cheaper than hiring a virtual assistant to copy-paste posts for five hours a week.

## The workflow, step by step

**Step 1: Log the idea**
When I have a topic, I create a record in the Ideas table. I fill in the working title, target keyword, intended platform, and a priority number from one to five. I do not write the article yet.

**Step 2: Draft in Google Docs**
Once I decide to write a piece, I change the status to In Draft. Make automatically creates a Google Doc in a folder named after the website and pastes the title and keyword into the header. I write the full article there, including headings and image placeholders.

**Step 3: Trigger the build**
When the draft is finished, I change the Airtable status to Ready for Build. This fires a Make scenario that does the following:
- Pulls the text from Google Docs
- Strips out doc-specific formatting that breaks in WordPress
- Creates a new WordPress post with the title, slug, and body text
- Sets the post status to Draft, not Published
- Writes the WordPress post ID back into Airtable

**Step 4: Human review**
I open the WordPress draft, check the formatting, insert images, set the category, and add a featured image. I never skip this step. Automation handles the move, but I handle the quality gate.

**Step 5: Publish and log**
When I hit Publish in WordPress, a second Make scenario updates the Airtable record to Published, records the URL, and logs the publication date. That record feeds my archive page automatically.

## Specific numbers I track

- **Time spent formatting per article**: dropped from about 45 minutes to under 5 minutes.
- **Articles in backlog**: I aim to keep no more than six in the Scheduled table at any time. More than that and the queue feels like a debt instead of a buffer.
- **Failed automations per month**: usually one or two, most often because a Google Doc lost its sharing permission or a WordPress API connection timed out.

## One honest limitation

Automation is excellent at moving content, but it is bad at voice. If I let the system publish without my review, the posts read like they were assembled by a robot because the transitions between sections feel mechanical. I still spend the bulk of my writing time on the intro and the conclusion, because those are the parts readers remember and the parts automation cannot fake.

## What I would change if I started over

I would begin with only one website. Building the same automation across three sites at once meant debugging three separate WordPress APIs when one connection broke. A single-site pilot would have found the permission errors and formatting edge cases faster.

If you want to replicate this, start with one Air
