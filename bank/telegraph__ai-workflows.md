# AI workflows

# How I Built an AI Workflow That Pays My Bills

I used to spend four hours every morning rewriting product descriptions for a niche e-commerce store. By noon I was exhausted, and by the end of the month I had made barely enough to cover the software subscriptions. I needed a system that could handle volume without burning me out, so I built an AI workflow around three rules: capture everything in one place, let the machine do the first draft, and reserve my human energy for the final 20 percent that actually converts readers into buyers.

Here is the exact workflow I run, the tools I use, and the numbers behind it.

## The workflow in five steps

**Step 1: Idea intake**  
I keep a single Google Sheet titled "Content Pipeline." Columns include topic, target keyword, intended platform, status, and publish date. When I find a topic worth covering—usually from customer questions, competitor gaps, or search autocomplete—I drop it in the sheet with a priority score from one to five. Nothing enters production without a score of four or five.

**Step 2: Automated outline generation**  
I use Make to watch that sheet. When a row moves to "Ready," Make sends the topic and keyword to a large-language-model API with a strict prompt: generate an H1, three to five H2 sections, and a bullet-point list of what each section must cover. The prompt forbids fluff introductions and demands at least one specific example per section. The API returns the outline, and Make writes it back into the same Google Sheet row.

**Step 3: First draft**  
I open the outline in a separate document and feed it back to the same LLM API with a second prompt: "Write a 900-word article based on this outline. Use short paragraphs. Include one data point or statistic in the body. End with a clear call to action." The draft lands in Google Docs within sixty seconds.

**Step 4: Human edit**  
This is the only manual block in the chain. I read the draft aloud and check three things: factual accuracy, voice consistency, and whether the call to action matches the product I am actually promoting. I cut any sentence that sounds like it was written by a committee. I typically spend fifteen minutes on this stage. If the draft needs more than a rewrite, I kill it and move on.

**Step 5: Publish and distribute**  
Once the draft is marked "Approved" in the sheet, Make pushes it to WordPress as a draft post, creates a social-media caption in Notion, and adds the URL to my email newsletter queue. I review the WordPress draft, hit publish, and the piece is live.

## The tools I actually use

- **Google Sheets:** the database and trigger point for everything.
- **Make:** the automation layer that moves data between apps without me clicking buttons.
- **A large-language-model API:** for outlines and first drafts. I connect via API rather than a chat window so the process stays programmable.
- **Google Docs:** where the human edit happens.
- **WordPress:** the publishing endpoint.
- **Notion:** where I store the final social captions and newsletter copy before they go out.

I do not use a dozen different AI tools. I use two prompts, one automation scenario, and one spreadsheet. Adding more tools only adds more places for things to break.

## The numbers

Before this workflow, I published three pieces per week and spent roughly thirty hours on research, writing, and formatting. Now I publish ten pieces per week in about six hours of total human time. At my average client rate, that shift moved my monthly output from roughly $1,200 to $4,000 without increasing my hours. The cost of the API calls and automation stays under $40 per month.

## The honest
