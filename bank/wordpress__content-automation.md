# Content automation

# My Content Automation Setup for Niche Sites

I used to write every article by hand. That lasted three months before the backlog killed my momentum. I now run four niche sites and publish eight to twelve articles per month across them without writing every word myself. Here is the exact system I use, what it costs, and where it still breaks down.

## The stack

I keep the tool list short. Adding more software means more things to fix when something breaks.

- **Airtable** for the content calendar and idea backlog
- **Make** to move data between Airtable and WordPress
- **An API-based AI writing tool** for first drafts
- **Grammarly** for a first-pass grammar check
- **Copyscape** to verify originality before publishing
- **WordPress** as the publishing platform

Total monthly software cost runs about $60 to $90 depending on API usage.

## The workflow

**Step 1: Capture ideas in Airtable**
I maintain a base with four columns: topic, target keyword, intended audience, and status. I add ideas whenever I see a search gap or a product worth reviewing. I never write from a blank screen.

**Step 2: Build a brief**
Before any automation runs, I fill out a one-page brief: working title, target word count (usually 1,200 to 1,800 words), three subheadings I want included, and one personal example or data point I will insert manually later. The brief takes ten minutes.

**Step 3: Generate the draft**
Make watches Airtable. When I flip a record’s status to “Draft,” it sends the brief to the AI writing tool via API and pulls the output back into a WordPress post as a draft. I set the temperature low so the writing stays predictable.

**Step 4: Human edit**
This is the non-negotiable part. I open the draft and:
- Add the personal example from the brief
- Rewrite the introduction and conclusion in my own voice
- Cut any sentence that sounds like it was written by a committee
- Check every product claim or statistic against the source
- Run it through Grammarly and Copyscape

Editing takes twenty to forty minutes per article.

**Step 5: Schedule**
I set the post to publish and move the Airtable record to “Scheduled.” I batch this on Monday mornings for the whole week.

## The numbers

Before automation, one article took me three to four hours. Now, end-to-end, it takes me about forty-five minutes, and most of that is the human edit. My cost per published article is roughly $0.20 to $0.50 in API fees, not counting my time.

I aim for two articles per site per week. At that volume, I can keep four sites active without hiring a full-time writer.

## The honest limitation

Automation flattens voice. If I publish the raw AI output without heavy editing, the content reads fine but earns poorly because readers cannot tell who wrote it or why they should trust it. I treat automation as a way to produce a rough draft, not a finished article. Sites that rely entirely on unedited automated output eventually lose traffic because the content offers nothing a reader cannot get elsewhere.
