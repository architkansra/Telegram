# AI workflows

# How I Built an AI Workflow That Runs Without Me

I used to spend Tuesday mornings copying data from one spreadsheet to another, then rewriting the same email three times. It was boring, and I knew a machine could do it better. So I stopped doing it manually.

The first workflow I built took about four hours to set up. Here is what it looks like, step by step.

**Step 1: Catch the input.**  
A potential client fills out a form on my website. The form sends the data to Make, an automation platform that watches for new submissions. I use Make because it lets me map fields visually without writing code.

**Step 2: Enrich the data.**  
Make passes the lead’s name and company to Perplexity. I ask it to find one relevant detail about the company—a product launch, a leadership change, or a recent milestone—and return a single sentence. This costs less than a cent per run.

**Step 3: Draft the message.**  
The enriched data goes to Claude. My prompt tells it to write a short, plain-language outreach email using that one detail. I specify no hype words, no exclamation points, and a maximum of four sentences.

**Step 4: Route it for review.**  
Claude’s draft lands in a Notion database with a status set to “Needs Review.” Make also creates a Gmail draft with the lead’s email address already filled in.

**Step 5: Send or scrap.**  
Once a day, I open Notion, read the draft, and hit send or delete. Most days I send four out of five. The whole process takes me about eight minutes instead of the ninety minutes it used to take.

I run a second version of this workflow for invoice follow-ups. When a payment is seven days late, Make pulls the invoice number from Airtable, asks Claude to write a polite reminder, and drops it into my outbox. I have not written a collections email by hand in months.

The honest limitation is that the AI occasionally invents a detail or misses the tone I want. Because of that, I never let anything send without a human glance. The trade-off is speed versus total control: I save roughly seven hours a week, but I still have to babysit the output.

If you are starting from zero, pick one repetitive task that happens at least once a week, map the exact steps you take, and automate only the parts that follow the same pattern every time. Do not try to automate your judgment. Automate the drudgery around it instead.
