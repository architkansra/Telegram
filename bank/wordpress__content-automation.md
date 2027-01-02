# Content automation

# How I Automate Content Without Losing My Voice

I used to write every article by hand. I would stare at a blank document, research for hours, and publish one piece per week. The output was decent, but my income capped because my time capped. I built a content automation system to break that ceiling. It now handles the mechanical work while I keep the judgment.

Here is the exact setup I run.

## The Stack

I use five tools connected in a linear workflow:

- **Airtable** for the content calendar and idea queue
- **Make** as the automation glue between apps
- **OpenAI API** for drafting and outlining (costs roughly $0.08 to $0.15 per article)
- **WordPress REST API** for publishing without logging into the dashboard
- **Canva API** for feature image generation from templates

Total monthly software spend is under $100. I publish eight articles per week across two sites.

## The Workflow, Step by Step

**Step 1: Log the idea.**  
When a topic enters my head, I drop it into an Airtable base with three fields: keyword, target audience, and intended monetization angle (affiliate, ad, or product). I do not write the article yet. I just capture the seed.

**Step 2: Generate the outline.**  
A Make scenario watches the Airtable view. When a record moves to "Ready to Outline," it sends the keyword and audience to the language model API with a strict prompt: produce an H1, five H2s, and one bullet-point takeaway per section. The output lands back in Airtable.

**Step 3: Draft the body.**  
The same scenario takes the approved outline and asks the model to write each section under 300 words, using short sentences and no transitional fluff. I set the temperature to 0.7 so the copy stays readable but not robotic. The draft returns to Airtable as plain text.

**Step 4: Human edit.**  
This is the non-negotiable step. I open the draft and do three things: cut any sentence that sounds like a brochure, insert one specific example from my own experience, and rewrite the introduction so it makes a promise instead of stating the obvious. I spend twelve to fifteen minutes per article here.

**Step 5: Publish to WordPress.**  
Once I mark the record "Approved," Make pushes the title, body, meta description, and category to WordPress via the REST API. It sets the post to draft status, not live, so I can do a final preview. The feature image is generated from a Canva template and attached automatically.

**Step 6: Distribute.**  
A separate scenario pulls the published URL and writes three social variations—one for X, one for LinkedIn, one for a newsletter snippet. I paste those manually into my scheduling tool. I do not auto-post social because the tone needs a final read.

## What the Numbers Look Like

Before automation: one article per week, four to five hours of work, $0 direct software cost.

After automation: eight articles per week, about ninety minutes of my time (mostly editing and approval), roughly $4 to $6 per month in API fees. The cost per published piece is under one dollar. The bottleneck shifted from writing time to my editing capacity.

## The Honest Limitation

Automation is weak at opinion and personal narrative. The model can summarize what others say, but it cannot tell a story about a campaign that failed or a product I regretted buying. If I let it write those sections, the content reads like a generic encyclopedia entry. I reserve the first-person stories and strong takes for myself, and I use automation for research synthesis, structure, and first drafts.

## Why It Works
