# AI earning systems

# I Built an AI Content Pipeline That Earns Money While I Sleep

I wake up to a dashboard showing $412 earned overnight from articles I wrote six months ago. The system is simple: I feed a spreadsheet of evergreen questions into an automation scenario, an AI model drafts the articles, and a publishing workflow pushes them to my blog with affiliate links embedded. I spend about four hours a week maintaining it, and the rest runs without me.

Here is the exact stack I use and how it fits together.

## The Tools

- **Make.com** (automation glue between apps)
- **OpenAI API** (article generation)
- **WordPress** (publishing platform)
- **Google Sheets** (topic queue and performance tracking)
- **Gumroad** (digital product delivery)
- **ConvertKit** (email capture and follow-up sequence)

Total monthly software cost: roughly $89. Average API cost per article: $0.14.

## The Workflow

**Step 1: Build the topic queue.**  
I maintain a Google Sheet with three columns: search intent, target keyword, and monetization angle. I only add topics that answer a specific problem people search for repeatedly—"how to fix X," "best tool for Y," "alternative to Z." These do not expire.

**Step 2: Generate the draft.**  
When a row is marked "ready," Make.com sends the keyword and intent to the OpenAI API with a strict prompt: write a 1,200-word guide, include a short introduction, five numbered steps, a tool recommendation section, and a concluding summary. No fluff, no listicles of twenty items. The model returns the draft in under two minutes.

**Step 3: Human edit.**  
I paste the output into a text editor, cut the generic AI transitions ("In today's digital landscape..."), insert one personal example from my own testing, and add two screenshots. This takes twenty minutes per article. I publish directly to WordPress through the Make scenario.

**Step 4: Monetize.**  
Every article contains one affiliate link to a tool I actually use and one mention of my $47 digital product. The link goes through a Pretty Links redirect so I can track clicks. If a reader buys the product, they enter a seven-email sequence that teaches them how to use it.

**Step 5: Distribute.**  
On publication, the automation posts a summary to three social accounts and adds the subscriber to a newsletter list if they opted in through a popup on the page.

## The Numbers

I publish twelve articles per month. Each article costs about $0.14 in API fees and twenty minutes of my editing time. After three months, an average article earns between $30 and $90 per month in affiliate commissions and product sales. My top-performing article from last year still brings in roughly $210 monthly with zero maintenance.

My current monthly revenue from this pipeline ranges from $1,800 to $2,400. Profit after software and API costs is about $1,700.

## The Honest Limitation

The biggest trade-off is content drift. Because the AI generates drafts based on patterns in its training data, every third or fourth article comes back too generic to publish without a full rewrite. I estimate I discard or heavily rework 25 percent of what the model produces. The system saves time on research and first drafts, but it does not eliminate the need for editorial judgment. If you try to run it fully unattended, the quality drops and so does the revenue.

If you are looking for a way to separate your income from your hourly rate, this is the model I use. It is not passive from day one, but after the initial setup, the articles keep working long
