# Content automation

# My Content Automation Workflow for Niche Sites

I stopped writing every article by hand after I hit a ceiling at eight posts per month. That was the most I could produce while also managing site maintenance, email, and product updates. Now my system pushes out twenty articles a month, and I spend roughly four hours total on them.

Here is the exact setup.

## The stack

I use Google Sheets as the content calendar, Make.com to move data between apps, a large language model API for drafting, and WordPress for publishing. The whole chain costs under $30 per month in software and API fees, not including the WordPress hosting I already pay for.

## The workflow

**Step 1: Build the topic queue.**  
I keep a Google Sheet with four columns: target keyword, article type (review, how-to, listicle), word count target, and status. I add twenty rows at the start of the month. Each row is one article.

**Step 2: Create the prompt template.**  
I write one master prompt that includes the target keyword, word count, article type, and a tone instruction: "Write in first person. Include one specific example from personal experience. Avoid generic introductions." I save this template in Make.com so it never changes unless I edit it manually.

**Step 3: Generate the draft.**  
Make.com pulls the next row from the sheet, fills in the prompt template, sends it to the API, and receives the draft. It takes about ninety seconds per article. I generate five to ten drafts in one batch.

**Step 4: Human editing pass.**  
This is the non-negotiable step. I paste each draft into WordPress and spend fifteen to twenty minutes on it: I verify any product claims or numbers, insert a real screenshot or photo where relevant, rewrite the first paragraph so it does not sound like an encyclopedia, and add internal links to older posts on the same site.

**Step 5: Schedule and publish.**  
I set the post status to "Schedule" and pick a date two weeks out. I never publish automated drafts immediately. Spacing them out keeps the site looking steady instead of dumped.

## The honest limitation

Automation handles volume, not voice. The first draft from the API is structurally correct but usually flat. If I skip the editing pass, the article reads like every other site in the niche and earns less trust from readers. The time I save in writing gets spent in editing, which is fine—it is still faster than starting from a blank page—but the system only works if I treat the AI output as a rough draft, not a finished post.
