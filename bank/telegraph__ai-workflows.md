# AI workflows

# How I Automate Client Outreach With AI Workflows

I used to spend two full days every week writing outreach emails. It was repetitive, draining, and the part of my online business I liked least. Now I spend about thirty minutes reviewing drafts, and the rest happens automatically.

Here is the exact workflow I run, the tools I use, and where it still breaks down.

## The setup

I keep a master lead list in Google Sheets with five columns: name, company, website, email, and status. When I add a new row, a scenario in Make triggers the automation chain.

The chain works like this:

1. **Make** watches the spreadsheet for new rows.
2. **Perplexity** visits the company website and returns a three-sentence summary of what the business does and who runs it.
3. **OpenAI** takes that summary and my saved outreach template, then drafts a personalized email under 120 words.
4. The draft lands in my Gmail as a draft message, not a sent message.
5. I open Gmail, skim the draft, change anything that looks off, and hit send.
6. Make updates the row status to "Sent" and logs the thread link in Notion.

## The numbers

I run roughly 40 leads through this system per week. Before automation, each lead took me about twenty minutes to research and write. Now the machine handles the research and first draft in under ninety seconds. My active time per lead is down to about two minutes, mostly for review.

The monthly cost is about $18 across Perplexity and OpenAI API usage, plus the Make subscription I already pay for other automations. Setup took me one Saturday afternoon, roughly six hours of reading documentation and testing error paths.

## The honest limitation

The research step is not always accurate. Perplexity sometimes pulls outdated information or confuses two companies with similar names. Because of that, I never let the workflow send automatically. I review every draft before it goes out. If I removed that human checkpoint, I would save another ten minutes per week but risk sending a message with the wrong company name or a stale product reference. That trade-off is not worth it.

If you want to copy this, start with one tool and one trigger. Do not try to build the full chain on day one. Get the spreadsheet talking to Make first, add the AI writing step once that is stable, and keep the final send button under your own thumb.
