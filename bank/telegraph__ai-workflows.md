# AI workflows

# How I Built an AI Workflow That Earns While I Sleep

I used to write every client draft by hand, spending ninety minutes on research and another hour on editing. Now I run a repeatable AI workflow that handles the first four stages for me. I still write the final ten percent, but the machine does the heavy lifting. In a typical week I deliver four long-form pieces and keep about two hours of my own time for every article I publish.

Here is the exact setup I use, with the tools, steps, and numbers I track.

## The stack

- **Airtable** — holds the client brief, due date, and source links.
- **Make.com** — moves data between apps without me copying and pasting.
- **Perplexity** — pulls research summaries from live web sources.
- **Claude** — turns the research summary into a first draft.
- **Google Docs** — where I do my human edit and handoff.
- **Gmail** — sends the finished link and an invoice draft.

Each tool costs under fifty dollars per month combined, and the workflow scales whether I produce one piece or twenty.

## The five-step workflow

**Step 1: Capture the brief**  
The client fills out a short form. The response lands in an Airtable base with columns for topic, word count, tone, and reference URLs. I glance at the row and mark it "ready."

**Step 2: Automated research**  
Make watches the Airtable base. When a new row appears, it sends the topic and reference URLs to Perplexity. Perplexity returns a bulleted summary with citations. Make writes that summary back into the same Airtable record. This takes about ninety seconds.

**Step 3: Generate the draft**  
Make sends the research summary, the client’s tone notes, and the target word count to Claude. Claude outputs a 1,200-word first draft into a new Google Doc. I name the document using the client name and article title so it is easy to find later.

**Step 4: Human edit**  
I open the doc, read it aloud once, and rewrite the introduction and conclusion. I check the citations against the original links and fix any factual drift. This edit takes me twelve to fifteen minutes.

**Step 5: Delivery and billing**  
I change the Airtable status to "done." Make sends the Google Doc link to the client via Gmail and creates a draft invoice for two hundred dollars per piece. I review the invoice, hit send, and move on to the next row.

## The numbers I watch

- **Time per article:** 15 minutes of my work, down from 90 minutes manually.
- **Output:** 4 articles per week without adding extra hours.
- **Rate:** $200 per article, which works out to roughly $800 per hour of my actual editing time.
- **Error rate:** About one in ten drafts needs a full rewrite because the AI misunderstood the brief.

## The honest limitation

The workflow breaks when a client wants a distinctive personal voice. The model defaults to a clean, neutral tone that reads fine but sounds generic. I have to rewrite the opening and closing of every piece to match the client’s brand, and if the source URLs change before I finish editing, the citations can point to dead pages. I still treat the AI output as a rough draft, not a finished product.

If you are building something similar, start with one client and one type of article. Get the automation stable before you add more steps. The goal is not to remove yourself from the process; it is to remove the repetitive parts so you can focus on the editing and strategy that actually earns the fee.
