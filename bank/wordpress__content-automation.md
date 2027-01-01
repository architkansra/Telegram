# Content automation

# My Content Automation Stack for Passive Online Income

I used to write every article by hand. That lasted three months before I burned out. Now I run a content pipeline that publishes on a schedule without me touching the keyboard on publication day.

Here is the exact setup I use, what it costs, and where it still needs me.

## The Stack

I keep the tool list small. More tools mean more break points.

- **Airtable:** Holds the backlog. One base with columns for keyword, target word count, status, and publish date.
- **Make.com:** Glues everything together. Watches Airtable, sends prompts, and pushes finished drafts to WordPress.
- **OpenAI API:** Writes the first draft. I use the API, not the chat interface, so the cost stays under a dollar per article.
- **WordPress:** Self-hosted. Receives posts via the REST API and schedules them.
- **Grammarly:** Runs a final check before anything goes live.

Total monthly cost sits under $100, not including hosting.

## The Process, Step by Step

**Step 1: Fill the backlog.**  
I drop keywords into Airtable with a status of “Ready.” I do not write titles or outlines here. Just the keyword and a rough word count target, usually 1,200 to 1,800 words.

**Step 2: Trigger the build.**  
In Make, a scenario watches for records where status equals “Ready.” When it finds one, it grabs the keyword and sends it to the OpenAI API with a prompt that looks like this:

> Write a 1,500-word informational article about [keyword]. Use H2 headings. Include the keyword in the first paragraph. Do not use a conclusion that says “in conclusion.” Keep paragraphs under three sentences.

**Step 3: Review the draft.**  
Make drops the output into a Google Doc. I open it, read it once, and make three specific changes:
- Rewrite the first two paragraphs so they sound like me.
- Insert one real example or number from my own experience.
- Check that the H2 headers actually match the content below them.

This editing step takes 15 to 20 minutes per article.

**Step 4: Publish.**  
I change the Airtable status to “Publish.” Make pushes the text to WordPress via the REST API, sets the category, and schedules it for 9:00 AM on the next available Tuesday or Thursday.

## Why This Fits an Online-Earning System

I run this mainly for informational sites that earn through ads and affiliate links. The math works because volume matters in those models. Publishing three articles a week means 156 articles a year. At even a modest traffic rate per article, that adds up to a baseline income that does not depend on me writing every morning.

Automation also removes the decision fatigue. I do not wake up wondering what to write. I look at the Airtable queue, pick the next keyword, and let the scenario build the skeleton.

## The Honest Limitation

The drafts are grammatically clean but often generic. If I publish them exactly as the AI writes them, bounce rates climb and affiliate clicks drop. Automation handles volume; it does not replace judgment. I still spend about 20 minutes per article rewriting the intro and adding a personal detail. Skip that step, and the content reads like filler.

That trade-off is worth it for me. Writing 156 articles by hand would take months. Building the pipeline took one weekend, and now the system runs while I sleep.
