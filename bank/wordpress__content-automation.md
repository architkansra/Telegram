# Content automation

# How I Automate Content Publishing Without Losing Quality

I used to spend six hours every week copying drafts into WordPress, formatting headings, and resizing images. That left me with roughly two hours for actual writing. I built a content automation system to flip that ratio. It now handles the mechanical work while I keep control of the editing and publishing decisions.

## The Setup I Use

I run this on a stack of four tools:

- **Airtable** for the content database
- **Google Docs** for drafting
- **Make** (formerly Integromat) for the automation logic
- **WordPress** as the publishing platform

My Airtable base has one main table called "Content Queue" with these fields: Title, Outline, Draft Link, Status, Target Keyword, Category, Featured Image URL, and Meta Description. Status options are Idea, Drafting, Ready for Review, and Scheduled.

## Step 1: Capture and Draft

When I have a topic, I create a row in Airtable and set the status to Idea. I add a working title, a bullet-point outline, and the target keyword. Then I write the full draft in Google Docs and paste the doc link into the Draft Link field. Once the draft is finished, I change the status to Ready for Review.

That status change is the trigger for everything that follows.

## Step 2: Move Content to WordPress

I have a Make scenario that watches the Airtable table. When a record moves to Ready for Review, the scenario does the following:

1. Creates a new draft post in WordPress.
2. Maps the Airtable Title field to the WordPress post title.
3. Pulls the Google Docs content, converts it to HTML, and inserts it into the WordPress post content.
4. Sets the post category based on the Airtable Category field.
5. Fills the Yoast SEO meta description using the Airtable Meta Description field.
6. Assigns the Featured Image URL as the post’s featured image.

The result is a WordPress draft, not a live post. I open the draft, read it once, and make any final edits before clicking Schedule or Publish.

## Step 3: Cross-Post Automation

After a post is published in WordPress, a second Make scenario triggers. It sends a short summary and link to my LinkedIn page and Twitter account. I keep the social copy separate from the blog post so each platform gets a native-style message instead of an auto-shared headline.

## What This Produces in Real Terms

I publish 12 posts per month through this system. The initial setup took one weekend of configuration. Once running, I save about five hours per week on formatting, uploading, and manual distribution. The time I reclaim goes back into research and editing, which is where the actual value lives.

## The Honest Limitation

Automation handles the plumbing, not the voice. If I skip the manual review pass and publish directly from the draft, engagement drops noticeably. The system can move text from one place to another, but it cannot tell whether a paragraph sounds stiff or whether an example actually helps the reader. I treat automation as a distribution layer, not a replacement for editorial judgment.

If you are considering this, start with one tool connection—Airtable to WordPress drafts—before adding social cross-posting or image automation. It is easier to fix a broken scenario when you only have one moving part.
