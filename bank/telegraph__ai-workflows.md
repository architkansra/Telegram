# AI workflows

# My AI Workflow for Automated Online Earnings

I used to spend four hours every Monday manually formatting client briefs, researching prospects, and drafting outreach emails. That changed when I stopped treating AI as a chatbot and started treating it as an assembly line.

Here is the exact workflow I run, the tools I use, and the numbers behind it.

## The workflow in five steps

**Step 1: Capture.**  
A prospect fills out a Tally form on my site. The submission lands instantly in an Airtable base with columns for name, website, budget, and project type. This is the trigger. No manual copying.

**Step 2: Enrich.**  
Make watches that Airtable base. When a new row appears, it sends the prospect's website URL to Perplexity with a prompt asking for three specific details: what the company does, who their main competitors are, and one recent pain point I can reference. Perplexity returns a short summary, which Make writes back into Airtable.

**Step 3: Draft.**  
The enriched row triggers an OpenAI API call. I use a saved prompt that instructs the model to write a 120-word outreach email in my voice, referencing the pain point from Step 2, offering one specific audit idea, and ending with a low-friction call to action. The draft lands in a separate Airtable view labeled "Needs Review."

**Step 4: Approve.**  
I open that view once per day, usually with coffee. I read each draft, change anything that sounds off, and flip a single-status field to "Ready to Send." This human checkpoint takes about eight minutes for ten prospects.

**Step 5: Send and track.**  
Make sends the approved draft through Gmail using my actual inbox (not a generic SMTP blast). It logs the sent date in Airtable and sets a reminder to follow up in four days if there is no reply.

## The numbers

- **Time spent:** I cut weekly outreach from four hours to roughly forty minutes.
- **Volume:** The workflow handles forty prospects per week without me writing a single first draft from scratch.
- **Cost:** Tally (free tier), Airtable (free tier), Make ($9/month), Perplexity ($20/month), and OpenAI API usage (~$3–$8/month at my volume). Total: under forty dollars per month.
- **Reply rate:** Roughly 18 percent, which is only slightly below what I got when I wrote every email by hand, but at five times the volume.

## The honest limitation

The AI still hallucinates company details or misses subtle tone cues. If I remove the human review step and let it send automatically, my reply rate drops by about half because the emails feel generic or get facts wrong. I trade full automation for accuracy. That checkpoint is non-negotiable.

If you want to replicate this, start with just two steps: capture and draft. Add enrichment and auto-send only after you have edited enough AI output to know exactly where it fails.
