# Content automation

# How I Automated 80% of My Content Pipeline (And Where It Still Breaks)

I run a small content operation: one blog, one newsletter, two social channels, and a handful of landing pages. For two years I did everything manually. Write in Google Docs, paste into WordPress, format, schedule, then copy-paste excerpts to Twitter, LinkedIn, and the email tool. Roughly fourteen hours a week just moving words between boxes.

I now spend about three hours a week on the same output. Here is the exact stack, the order I built it, and the one place the whole thing still falls apart.

## The Core Idea

Content automation is not "let AI write everything." It is removing the handoffs between tools. The writing still matters. The formatting, scheduling, cross-posting, and resizing do not need a human.

My pipeline has four stages: draft, publish, repurpose, distribute. I automated stages two through four almost fully. Stage one I kept manual, with one assist.

## Stage 1: Drafting (Manual, With One Assist)

I write in Notion. Every piece starts as a blank page with a fixed template: hook, three supporting points, one story, one takeaway, CTA. The template forces structure and cuts drafting time by about a third.

The assist: I use a saved prompt in Claude to generate five headline variations and three intro hooks from my outline. I pick one and rewrite it. That step saves roughly fifteen minutes per piece. I do not let it write the body. When I tried, the voice went flat and edits took longer than writing.

## Stage 2: Publish (Automated)

This is where Make (formerly Integromat) does the heavy lifting. My Notion database has a status column. When I flip a piece to "Ready," a Make scenario fires:

1. It pulls the Notion page content via the Notion API.
2. It converts the markdown to HTML with a custom formatter (I use a small Python script on a $5/month droplet, because Make's built-in markdown handling mangles tables).
3. It creates a WordPress draft via the REST API, maps the title, sets the category and tags from Notion properties, and assigns the featured image from a URL I store in the same row.
4. It sends me a Slack message: "Draft created: [title]. Review and publish."

I review, hit publish, and WordPress handles the RSS. Total human time: ninety seconds.

The featured image trick matters. I keep a folder of pre-made 1200x630 images in Cloudinary, named by topic slug. The Notion row holds the slug. Make builds the URL. No more uploading images by hand.

## Stage 3: Repurpose (Mostly Automated)

Once published, a second Make scenario triggers on the WordPress "post published" webhook:

- It pulls the full post body.
- It sends the text to a Claude API call with a fixed prompt: "Extract three short posts for LinkedIn (under 1300 chars each, conversational, one idea per post) and five tweets (under 280 chars). Return JSON only."
- The JSON lands in a Google Sheet tab called "Queue."
- Each row has a scheduled date/time column and a "Channel" column.

I review the repurposed copy in the Sheet once a week, edit maybe two out of eight pieces, and approve the rest. That review takes about twenty minutes.

## Stage 4: Distribute (Fully Automated)

Buffer's API handles scheduling. A third Make scenario watches the Google Sheet. When a row's "Status" flips to "Approved" and its scheduled time is within the next hour, it pushes the content to Buffer, which posts to LinkedIn or Twitter at the set time.

For the newsletter, I use Beehiiv's API. A weekly scenario pulls all posts published in the last seven days from WordPress, compiles them into a digest template, and creates a draft campaign in Beehiiv. I add a short personal intro, hit send. Twenty minutes, once a week.

## The Numbers

Before: ~14 hours/week across writing, formatting, scheduling, cross-posting.
After: ~3 hours/week. Breakdown: 2 hours drafting, 30 minutes reviewing repurposed copy, 20 minutes newsletter intro, 10 minutes monitoring.

Monthly tool cost: Make ($9), Cloudinary free tier, Buffer ($6), Beehiiv free tier, Notion free tier, droplet ($5). Under $25/month. The $5 droplet is the only thing I could not replace with a free tool, because I needed reliable markdown-to-HTML conversion for tables.

## The Honest Limitation

Here is where it breaks: when a post needs a visual, a chart, a custom graphic, or an embedded tool, the pipeline stalls. Make cannot generate images (reliably). I tried DALL-E API calls for thumbnails and got inconsistent branding. I tried Canva's API and the templates look generic. So anything visual still requires me to open Canva, build the asset, upload to Cloudinary, and paste the slug into Notion. That is maybe two hours a week of manual work I cannot eliminate without sacrificing quality.

The second weak point: repurposed copy. Claude's output is 70% usable. The remaining 30% needs human editing for voice. If I published it raw, my LinkedIn would sound like every other AI account. So the "automated" repurposing is really "automated drafting with human review." Anyone selling you fully hands-off repurposing is either lowering quality or lying.

## Where I Would Start

If you are building this from zero, do not build all four stages at once. Start with Stage 2 (publish). Getting drafts into WordPress automatically with correct metadata is the highest leverage, lowest risk step. It saved me about three hours a week immediately and taught me the Make + API pattern I reused everywhere else.

Then add Stage 4 (distribute). Then Stage 3. Keep Stage 1 manual until you genuinely understand your own voice, then add small assists.

The whole build took me about six weekends. The maintenance is maybe thirty minutes a month, mostly when an API changes a field name and a scenario silently fails. I added error notifications to Slack for every scenario. That single change cut my "why didn't this post" debugging time to near zero.

Automation is not a product. It is a habit of removing friction one handoff at a time. Start with the handoff that annoys you most. Measure hours saved. Move on.
