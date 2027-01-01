# Content automation

# How I Automate Content Publishing Without Losing Quality

I publish three articles a week across two niche sites without writing a single draft from scratch. My setup runs on a stack of four tools: Airtable, Make, the OpenAI API, and the WordPress REST API. The total monthly cost stays under $60, and the system moves a piece from keyword to published post in under an hour of my active time.

Here is the exact workflow I use.

## Step 1: Build the keyword queue

I keep a master list in Airtable. Each record has three fields: Keyword, Status, and Draft. I start with 50 to 100 low-competition phrases relevant to my niche. When I need content, I change the Status field to "To Do."

## Step 2: Generate the draft

Make watches the Airtable base. When a record flips to "To Do," Make pulls the keyword and sends a prompt to the OpenAI API. The prompt asks for an 800-word article with an H1, three H2 sections, bullet points, and a conclusion. It returns raw markdown text.

Make writes that text back into the Draft field and updates the Status to "Draft Ready." This happens automatically; I do not touch the article yet.

## Step 3: Human review and edit

I open Airtable and read the draft. I change the introduction to match my voice, add one specific example from my own experience, and insert any internal links to older posts. I also replace generic placeholders with real product names or data points where I have them. This editing step takes me about 15 minutes per article.

When the draft is final, I set Status to "Publish."

## Step 4: Push to WordPress

Make watches for the "Publish" status. It sends a POST request to the WordPress REST API endpoint `/wp/v2/posts` with the title, content, status set to "publish," and the category ID I predefined. The post goes live immediately.

If I want a schedule instead, I add a date field in Airtable and tell Make to hold the request until that date, then send it as `status: future` with the `date_gmt` parameter.

## The honest limitation

Automation handles structure and first drafts well, but it cannot perform original reporting or share personal case studies. If my audience expects first-hand experience, I must rewrite the opening and add my own screenshots or test results. The trade-off is speed versus authenticity: the system saves me hours of typing, but I still need to inject real-world proof or the content feels generic.

## Maintenance routine

Once a month, I review the Airtable base and archive posts that performed poorly. I add new keywords based on search console data, and I tweak the OpenAI prompt if the output starts repeating the same phrases. The rest of the pipeline runs without intervention.

This setup will not replace a writer, but it removes the blank page. If you have a repeatable content format—roundups, how-tos, or listicles—you can build the same loop and keep your sites updated without writing every word yourself.
