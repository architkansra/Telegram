# Content automation

# How I Automate Content Without Losing the Signal

I run three niche sites that publish twice a week. I do not write most of the words anymore. A few years ago I was burning six hours every Monday drafting outlines, fighting blank pages, and formatting headers in WordPress. Now I spend about forty-five minutes a week reviewing what the system built, and the rest of the time goes to link building and email outreach.

Here is the exact stack and workflow I use, what it costs, and where it still fails.

## The tools I actually pay for

- **Airtable:** My content database. One base holds every article idea, keyword, draft, and published URL.
- **Make:** The automation glue that watches Airtable and moves data between apps.
- **OpenAI API:** Writes the first draft. I use the API directly, not the chat interface, because it is cheaper and scriptable.
- **WordPress REST API:** Publishes the draft directly to my sites so I never log into the admin panel just to hit "Publish."
- **Unsplash API:** Pulls a free featured image based on the article keyword.
- **Hemingway Editor:** I paste the final draft here before publishing to catch passive voice and hard-to-read sentences.

## The workflow, step by step

**1. Queue the ideas in Airtable**
I keep a table with these columns: `Keyword`, `Target Word Count`, `Status`, `Draft`, `Featured Image URL`, `Published URL`, and `Notes`. When I find a keyword worth targeting—usually through a quick check in Ahrefs or Semrush—I add a row and set Status to `Ready`.

**2. Make watches for `Ready` status**
A Make scenario runs every hour. When it sees a row marked `Ready`, it triggers the next step. I do not use real-time webhooks because hourly batches are easier to debug if something breaks.

**3. Generate the draft via the OpenAI API**
Make sends a prompt to the OpenAI API. The prompt looks roughly like this:

> Write an 800-word informational article about [Keyword]. Use H2 headings for each major section. Include an introduction, three body sections, and a short conclusion. Do not use a generic opening like "In today's world." Keep sentences under twenty-five words where possible. End with a call to action that fits a product review context.

The API returns the text, and Make writes it into the `Draft` field in Airtable.

**4. Pull a featured image**
The same Make scenario calls the Unsplash API with the keyword as the search term, grabs the first relevant photo URL, and puts it in the `Featured Image URL` field.

**5. Push to WordPress as a draft**
Make sends a POST request to the WordPress REST API endpoint `/wp/v2/posts`. It sets the title, content, status to `draft`, and assigns the featured image if the site supports it through the API. I now have a draft sitting in WordPress that I never had to type.

**6. My mandatory human pass**
I open the WordPress draft, read it once through, and fix three things every single time:
- At least one statistic or product price that the AI invented.
- The introduction, which is usually too broad.
- Internal links to older articles on the same site.

This edit takes ten to fifteen minutes per article. Then I change Status to `Published` in Airtable and hit Publish in WordPress.

## What it costs and what it produces

- **API cost:** Roughly $0.30 to $0.60 per article, depending on length and model. For six articles a week across three sites, I spend under $15 a month on generation.
- **Time:** Forty-five minutes of review per week, down from roughly eighteen hours of
