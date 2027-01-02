# Content automation

# My Content Automation Setup for WordPress

I run content automation for three niche sites, and the goal was never to remove writing from the process. It was to remove the friction between an idea and a published post.

Here is the exact system I use, the tools in the stack, and the one trade-off I accept.

## The stack

- **Airtable:** Content calendar. Each record holds the working title, target keyword, draft status, Google Doc link, and publish date.
- **Make:** Moves a record from "Ready" to "Scheduled" in WordPress by creating a draft post and mapping the custom fields.
- **Google Docs:** Where the actual writing happens. I use one master template with H1, H2 placeholders, an intro section, body section, and CTA block.
- **Grammarly:** Catches grammar and readability issues before the draft hits WordPress.
- **Canva:** Feature images are built from a single template. I swap the headline text, change the background color if needed, and export.
- **WordPress:** Native scheduler handles the publish time. No extra plugins required.

## The workflow, step by step

**Step 1: Log the idea.**  
I add a row to Airtable with the keyword, the angle, and a one-sentence hook. If I cannot write that hook in one sentence, the idea stays in the backlog.

**Step 2: Outline in Google Docs.**  
Using the template, I fill in the H1 and three to five H2s. I add bullet points under each H2 so I know exactly what belongs in that section. This takes about ten minutes.

**Step 3: Draft.**  
I write straight through without editing. Target length is 1,200 words. I aim to finish a draft in twenty-five to thirty minutes.

**Step 4: Edit and polish.**  
I paste the draft into Grammarly, fix the critical issues, then read it aloud once to catch awkward phrasing. Total cleanup time: eight to ten minutes.

**Step 5: Make the feature image.**  
I open the Canva template, replace the text with the post title, and download the image at 1200 x 630 pixels.

**Step 6: Publish to WordPress.**  
I copy the title and body into a new WordPress post, add the feature image, select the category and tags, set the featured image, and schedule it. Make can automate the draft creation, but I still do the final upload manually so I can check formatting.

## The numbers

I publish three posts per week across the three sites. Before this setup, each post took me roughly ninety minutes from idea to schedule. Now it takes about forty minutes. The initial build of the Airtable base, Make scenario, and Canva template took two weekends. After that, the only recurring maintenance is tweaking the Canva template once every few months and reviewing the Make scenario if WordPress changes its API.

## The honest limitation

Automation speeds up production, but it does not replace judgment. If I put a weak keyword or a thin angle into the system, the automation simply publishes mediocre content faster. The real trade-off is that templates can make posts sound samey if I do not manually rewrite the introduction and conclusion of every piece. I spend the last five minutes of each draft specifically on those two sections so the voice does not feel robotic.

If you are building something similar, start with one site and one tool. Get the Airtable-to-WordPress connection working before you add Canva or Make. A broken automation costs more time than it saves.
