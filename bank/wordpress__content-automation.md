# Content automation

# How I Automate Content for My WordPress Sites

I run four niche WordPress sites that earn through affiliate links and display ads. I do not write every post by hand. Instead, I use a content automation pipeline that moves a topic from a spreadsheet to a scheduled draft with almost no manual typing.

Here is the exact setup I use, the numbers behind it, and the one trade-off I cannot ignore.

## The stack

- **Google Sheets** — holds my topic queue, target keywords, and affiliate merchant names.
- **Make** — watches the sheet and moves data between apps.
- **OpenAI API** — writes the first draft based on a prompt I control.
- **WordPress** — receives the draft and schedules publication.
- **Unsplash** — supplies a featured image via direct URL.

## The workflow

**Step 1: Queue the topic**
I add a row to the sheet with the working title, primary keyword, target word count, and the affiliate product I want to mention. I only add topics I have already validated for search intent.

**Step 2: Generate the draft**
Make watches for new rows. When it sees one, it sends a prompt to the API that includes the keyword, word count, and required affiliate mention. The API returns a full article draft, including an H1, subheadings, and a short conclusion.

**Step 3: Attach an image**
Make pulls a relevant photo from Unsplash using a keyword match and attaches the image URL to the WordPress post.

**Step 4: Publish as draft**
The automation creates a new WordPress post, sets it to draft status, and assigns the default category. It never publishes automatically.

**Step 5: My human pass**
I open each draft and spend roughly 10 to 15 minutes editing it. I add one personal example, check that internal links point to existing posts on the same site, verify the affiliate link works, and rewrite any section that sounds generic. Then I set a publish date.

## The numbers

Across my four sites, I publish three posts per week per site, which is twelve posts total. Before automation, writing that much content took me about six hours a week. Now, the automation produces the first drafts in minutes, and my total editing time is about 45 minutes per week.

The monthly cost for Make operations and API usage stays under $60, depending on volume. That is cheaper than hiring a freelance writer for even a single long-form article.

## The honest limitation

The trade-off is voice. Automated drafts are factually correct but flat. If I skip the human edit and publish raw output, readers bounce faster and affiliate clicks drop. I cannot fully remove myself from the process; the automation handles the blank page, but I still have to supply the perspective that keeps people reading.
