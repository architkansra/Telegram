# AI workflows

# My AI Workflow for Automated Online Earnings

I spend about four hours a week maintaining a system that publishes content, answers customer questions, and sends invoices while I do other work. It is not fully autonomous, and it does not write everything for me, but it handles the repetitive parts of my online business so I can focus on strategy and client relationships.

Here is the exact workflow I use, the tools I pay for, and the numbers behind it.

## The stack

- **Make.com** as the automation glue
- **OpenAI API** for drafting and summarizing
- **Airtable** as the lead and project database
- **Gmail** for outgoing drafts
- **Stripe** for payment links
- **Notion** for client project tracking

## The workflow step by step

**Step 1: Capture.** A potential client fills out a short intake form on my website. The form feeds directly into an Airtable base with fields for name, email, budget, project type, and a brief description of what they need.

**Step 2: Trigger.** Make watches that Airtable base. Whenever a new record appears, the scenario starts.

**Step 3: AI draft.** Make sends the lead details to the OpenAI API with a prompt I wrote and refined over three months. The prompt instructs the model to write a short, personalized email that references the client's specific project, mentions one relevant case study from my portfolio, and asks one qualifying question. The output returns to Make.

**Step 4: Human review.** Make creates a draft email in Gmail but does not send it. I open the draft, make small edits—usually changing the opening line and cutting any overly formal phrasing—and hit send myself. This step takes about two minutes per lead.

**Step 5: Close the loop.** If the client replies "yes," I move the Airtable record to a "Closed" view. That triggers a second Make scenario that generates a Stripe payment link for a 50 percent deposit and creates a corresponding page in Notion with the project timeline and deliverables.

## The numbers

I process roughly 50 inbound leads per month through this system. About 30 percent turn into paid projects. My average project fee is $800. Before I built this workflow, I spent roughly ten hours a week on manual admin: copying form data, writing first-draft emails, and chasing deposits. Now I spend four hours a week reviewing AI drafts and fixing automation errors. The rest of that time goes into actual client work.

## The honest limitation

The trade-off is fragility. When an API key rotates, a Make module changes, or the AI model starts producing stiff, corporate-sounding copy, the workflow breaks or produces garbage. I review the system weekly, and I still rewrite about 40 percent of the AI-generated drafts because the tone can drift. The automation saves time, but it does not eliminate the need for a human editor.

## How I started

I did not build all of this at once. I began with one scenario: new Airtable record to Gmail draft. Once that ran reliably for a month, I added the Stripe and Notion steps. If you are building your own version, start with a single repetitive task you hate doing, automate just that task, and expand only after it has run without errors for thirty days.
