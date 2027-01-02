# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks I Actually Run on Free Tools

I run four automations that cost me nothing in software fees. Together they save roughly five hours a week of copying, reminding, and filing. None of them are clever. They are boring, repeatable workflows built from free tiers and a little discipline.

The trade-off is brittleness. Free automations break when an API changes, a token expires, or a vendor quietly lowers a limit. I spend about one hour per month repairing them, and I would not use this stack for anything that must never fail.

## Playbook 1: Lead Intake Without a CRM Subscription

**Tools:** Google Forms, Google Sheets, Gmail, Trello free board, and one automation tool free tier.

**What it does:** Captures a lead, records it, sends a reply, and creates a follow-up card.

**Steps:**

1. Create a Google Form with name, email, company, and need.
2. Link responses to a Google Sheet.
3. Add columns for `status`, `owner`, and `next action`.
4. Trigger an automation when a new row appears.
5. Send a templated Gmail reply with a calendar link.
6. Create a Trello card in the `New Leads` list with the email as the card title.
7. Set the card due date to three business days out.

**Guardrail:** Keep the form to five fields or fewer. Long forms reduce completion, and automation cannot fix a form people abandon.

## Playbook 2: Invoice Follow-Up That Does Not Nag Manually

**Tools:** Google Sheets, Gmail, and an automation tool that supports delays.

**What it does:** Sends one polite reminder after an invoice ages, then escalates.

**Sheet columns:**
- Client
- Invoice number
- Amount
- Sent date
- Due date
- Status
- Last reminder date

**Steps:**

1. Add a row when an invoice is sent.
2. Set status to `sent`.
3. Wait seven days after the due date.
4. If status is still `sent` or `partial`, send reminder email one.
5. Update `last reminder date`.
6. Wait another seven days.
7. If still unpaid, send reminder email two and move status to `escalated`.
8. Create a Trello card or task for a personal call.

**Guardrail:** Never automate a third reminder. After two, I call. Tone matters more than cadence, and a human voice prevents a client from feeling processed.

## Playbook 3: Content Repurposing Queue

**Tools:** Notion free workspace, Google Docs, Gmail.

**What it does:** Turns one finished article into a checklist of smaller assets.

I do not auto-post to social platforms. I auto-create the work order.

**Steps:**

1. When a Google Doc is moved to a `Published` folder, trigger an automation.
2. Create a Notion page in the `Repurpose Queue`.
3. Pre-fill the page with:
   - Source link
   - Three headline options
   - Five short post angles
   - One email newsletter angle
   - One short video script outline
4. Assign the page to me with a due date one week out.
5. Send myself an email with the Notion link and the phrase `Repurpose before archiving`.

**Guardrail:** The automation creates drafts, not published posts. Final wording stays human because audience trust is more valuable than posting speed.

## Playbook 4: Folder Backup With Naming Rules

**Tools:**
