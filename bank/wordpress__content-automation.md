# Content automation

# How I Automate Content Publishing Without Losing Quality

I used to spend my evenings copying drafts from Google Docs into WordPress, fixing heading tags, and resizing images by hand. It took me about four hours per article. I built a content automation system that cut that down to ninety minutes, and I have run it for years without missing a publish date.

Here is the exact setup I use.

## The stack

- **Airtable:** I keep my content calendar here. Each record holds a title, target keyword, outline, status, and publish date.
- **Make:** This is the automation glue. It watches Airtable for status changes and moves data between tools.
- **OpenAI API:** I send the outline and keyword to a writing model to generate a first draft.
- **Google Docs:** The draft lands here for my review.
- **WordPress:** Once I approve the draft, Make pushes it to WordPress as a pending post.
- **Grammarly:** I run every approved draft through this before scheduling.

## The workflow, step by step

1. **Plan in Airtable.** I enter a topic, assign a primary keyword, and write a bullet-point outline. I set the status to "Ready to draft."
2. **Generate the first draft.** Make detects the status change, pulls the outline and keyword from Airtable, and sends them to the OpenAI API with a prompt I wrote once and rarely touch. The model returns a draft of roughly 800 to 1,200 words.
3. **Review in Google Docs.** Make creates a Google Doc with the raw output. I read it top to bottom. I rewrite the introduction, cut repetitive phrases, and add specific examples from my own work. I never publish AI output untouched.
4. **Push to WordPress.** When I change the Airtable status to "Ready to publish," Make creates a new WordPress post, maps the title and body, sets the category, and leaves it as a draft.
5. **Final check and schedule.** I open the WordPress draft, add internal links to older posts, set a featured image, and click schedule.

I typically produce twelve articles per month this way. The automation handles the mechanical parts—copying, pasting, formatting, and first-draft generation—but I still make every editorial call.

## The honest trade-off

Speed comes at the cost of voice. The writing model is grammatically correct, but it tends to flatten opinion and avoid strong claims. If I let it run unchecked, my content sounds like every other site in the niche. I spend the time I saved on editing specifically to restore my point of view, because automation can handle volume, but it cannot decide what is worth saying.

If you are considering this, start with one tool connection. Get Airtable talking to WordPress before you add AI drafting. Automate the boring logistics first, then layer in writing assistance once the pipeline is stable.
