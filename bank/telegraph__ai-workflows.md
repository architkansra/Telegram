# AI workflows

# How I Run an AI Lead-to-Invoice Workflow

I used to copy-paste client details from a form into an email, then rewrite the same pitch for every new lead. It took about 25 minutes per client, and I was losing weekends to admin.

Now I run a workflow that handles the intake, drafts the outreach, and queues the invoice. I still approve every message before it goes out, but the heavy lifting is done by a scenario I built in Make, connected to Airtable, the OpenAI API, and Stripe.

Here is the exact setup.

## The stack

- **Make** for the automation scenario
- **Airtable** as the lead database
- **OpenAI API** (GPT-4o, temperature 0.3, max tokens 400) for drafting
- **Gmail** for sending approved drafts
- **Stripe** for invoicing

## The four steps

**Step 1: Capture the lead.**  
A prospect fills out a short intake form. The submission creates a new record in Airtable with fields for name, company, budget, timeline, and project type. I use a single-select field called "Status" set to "New."

**Step 2: Enrich and draft.**  
Make watches the Airtable base. When a record hits "New," it sends the lead details to the OpenAI API with this prompt:

> Write a 120-word outreach email for a freelance copywriter. Tone: direct, no fluff. Reference the client's budget of {{Budget}} and timeline of {{Timeline}}. Include one specific question about their current project. End with a Calendly link. Do not use the words "excited" or "thrilled."

The API returns a draft, which Make writes back into an Airtable field called "AI Draft."

**Step 3: Human approval.**  
I open Airtable once a day. I read the AI draft, fix any hallucinated numbers, and change the Status to "Approved." If something is off, I edit the draft directly in Airtable and then set it to Approved. I never let the AI send without this click.

**Step 4: Send and invoice.**  
When Status flips to "Approved," Make sends the email through Gmail and creates a Stripe invoice for 50 percent of the quoted project fee. The client gets the draft and the invoice at the same time.

## The numbers

I process about 40 leads a month. The workflow saves me roughly six hours of writing and invoicing each month. Each approved lead generates an invoice averaging $350. The entire scenario costs me under $15 a month in API and platform fees.

## The limitation

The AI sometimes invents details or pulls the wrong custom field, especially when a lead uses odd capitalization in the form. Because of that, I trade full automation for accuracy. It is a semi-automated system, not a set-it-and-forget-it machine. If I skip the approval step, I end up sending emails with wrong names or mismatched budgets, which costs more time to fix than the automation saves.

If you want to replicate this, start with one scenario and one client type. Do not try to automate your entire business in a weekend. Build the approval step first, then remove it only when you trust the output.
