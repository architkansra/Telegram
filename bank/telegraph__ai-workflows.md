# AI workflows

# My AI Workflow for Automated Online Earnings

I stopped writing every piece of outreach by hand. My current system handles the first draft, the research, and the follow-up scheduling while I review the output in about fifteen minutes a day.

Here is the exact stack and the steps I follow.

## The tools I use

- **Make.com** for connecting apps without writing code
- **Airtable** as the database for leads, projects, and status tracking
- **Anthropic Claude** via API for drafting and summarizing
- **Perplexity** for background research on prospects and topics
- **Google Sheets** for quick exports and manual overrides

## The workflow, step by step

**Step 1: Capture.**  
A new lead enters Airtable through a form submission or a manual entry. The record includes name, company, website, and a notes field.

**Step 2: Research.**  
Make.com watches for new records. When one appears, it sends the company domain to Perplexity with a saved prompt asking for three recent initiatives, the likely decision-maker role, and one specific pain point. The response lands back in Airtable.

**Step 3: Drafting.**  
Claude receives the research summary and writes a 120-word outreach email. The prompt instructs it to avoid corporate buzzwords, mention one specific detail from the research, and end with a low-friction question. The draft is saved as a new record.

**Step 4: Human review.**  
I open Airtable once per day. I scan the drafts, change anything that sounds robotic, and flip a status field to "Approved." This takes me roughly fifteen minutes for fifty leads.

**Step 5: Distribution.**  
Approved records trigger an email send through my sending platform. If there is no reply in seven days, Make.com automatically queues a follow-up with a different angle.

## What the numbers look like

Before this setup, I wrote about ten personalized emails per hour and spent three hours a day on prospecting. Now I process fifty leads in the time it takes to drink a cup of coffee. My tool stack costs roughly two hundred dollars per month across API usage and platform subscriptions. The output volume is roughly five times higher than manual work, and my reply rate has stayed within five points of my handwritten baseline.

## The honest limitation

Automation magnifies mistakes. If my research prompt pulls the wrong company detail or Claude hallucinates a product feature, I can send fifty flawed emails before I notice the error during review. I still have to read every draft. The system saves writing time, but it does not remove the need for judgment.

If you are building this yourself, start with one trigger and one action. Get a single lead moving from form to draft automatically before you add research, follow-ups, or multiple AI models. A brittle workflow with five steps is worse than a simple one that actually runs.
