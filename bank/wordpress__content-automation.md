# Content automation

# How I Automate Content Without Losing My Voice

I used to spend entire mornings staring at a blank WordPress editor, typing and deleting the same first paragraph. The work got done, but it felt like I was clearing brush with scissors. Now I run a content pipeline that moves an idea from a note to a scheduled post without me touching the keyboard for most of the journey. Here is the system I built, what it costs, and where it still needs me.

## The setup

I use four pieces:

- **Airtable** as the idea database. Each record holds a working title, three keywords, a target word count, and a status field.
- **Make** (formerly Integromat) as the automation layer. It watches Airtable and moves data between tools.
- **OpenAI API** for drafting. I send a prompt built from the Airtable fields and receive back a full article draft.
- **WordPress REST API** for publishing. The finished draft lands in WordPress as a draft post, not live.

The whole stack runs on a schedule I set once. I do not open WordPress to write unless I am editing.

## The workflow

**Step 1: Capture.**  
When I have an idea, I add a row to Airtable. I write the title, list three keywords, set the word count to 800, and change the status to "Ready." That row is the only input I ever type.

**Step 2: Trigger.**  
Make monitors the Airtable base. When a record flips to "Ready," the scenario starts. It pulls the title, keywords, and word count into variables.

**Step 3: Draft.**  
Make sends a request to the OpenAI API. My prompt looks like this:

> Write an 800-word article titled "[title]" for a small-business audience. Include these keywords: [keywords]. Use short paragraphs. End with a clear recommendation. Do not use bullet points in the conclusion.

The API returns a draft. Make saves that text to a Google Doc for backup, then sends it to WordPress.

**Step 4: Publish to draft.**  
Using the WordPress REST API, Make creates a new post with the title and body. It sets the post status to "draft" and assigns the default category. I never see the raw machine output go live.

**Step 5: Human pass.**  
I open the WordPress draft. I read it aloud. I cut the introduction and write my own. I add one specific example from my own work—something the model cannot know. I check the keyword placement. Then I hit schedule or publish.

The whole cycle takes me about 12 minutes per post, most of it spent editing instead of composing.

## Numbers I track

- **Draft length:** 700 to 900 words per generation.
- **Editing time:** 10 to 15 minutes per article.
- **Batch size:** I queue 10 posts at a time.
- **Monthly cost:** About $22 for the automation platform and API usage combined, not including WordPress hosting.

## The honest limitation

Automation writes clean structure, but it does not have opinions. Every draft I receive reads like a competent encyclopedia entry: correct, balanced, and forgettable. The trade-off is that I must rewrite the opening and closing of every piece to inject a point of view or a personal story. If I skip that step, the content ranks technically but fails to connect. The machine handles volume; I handle voice.

## Why I keep it running

Before this system, I published one article every two weeks. Now I publish eight per month with the same editing time I used to spend on a single draft. The bottleneck moved from writing to reviewing, which is a much better problem to have.
