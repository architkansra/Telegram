# AI workflows

# My AI Workflow for Automated Online Earnings

I used to spend Friday afternoons copying lead details from a contact form into a spreadsheet, then writing follow-up emails one by one. Now I do almost none of that.

Here is the workflow I built, the tools I use, and what it actually costs to run.

## The setup

I connect four pieces:

1. **A form** where potential clients submit their project details.
2. **An automation platform** (I use Make; Zapier works the same way) that watches for new submissions.
3. **A large-language-model API** that reads the submission, scores the lead, and drafts a first response.
4. **A spreadsheet** where every lead and every AI draft gets logged for my review.

## The workflow, step by step

**Step 1: Capture the trigger.**  
When someone submits the form, the automation platform catches the payload instantly. It pulls the name, email, budget range, project type, and message text.

**Step 2: Send it to the AI.**  
I pass those fields into a prompt I wrote once and saved as a template. The prompt instructs the model to:
- Categorize the project (design, writing, development, or other).
- Score the lead from 1 to 10 based on budget and urgency.
- Draft a short, personalized first reply in my voice.

**Step 3: Log everything.**  
The automation writes a new row to my spreadsheet. Columns include the raw form data, the AI category, the AI score, the AI draft, and a status column I update manually.

**Step 4: Review and send.**  
I check the spreadsheet once a day. If the score is 8 or higher and the draft looks right, I copy it into my email client and send. If the score is lower, I rewrite the reply myself or archive the lead.

## Numbers that matter

I run roughly 30 to 50 leads through this system per month. Before automation, that manual intake and drafting took me about five hours a week. Now it takes me about thirty minutes of review time.

API costs stay under $20 per month. The automation platform’s basic tier covers my volume. The spreadsheet is free.

## The honest limitation

The model sometimes invents details or misses nuance in a lead’s message. It once quoted a timeline I cannot actually meet. Because of that, I never let the AI send final quotes, contracts, or pricing without my sign-off. It drafts; I decide.

## Why this holds up

The specific tools may change, but the pattern does not: capture an event, let a model do the first pass of thinking, log the result, and keep a human in the loop for anything that touches money or reputation. That is the workflow I run, and it works the same whether I am writing this in January or July, morning or night.
