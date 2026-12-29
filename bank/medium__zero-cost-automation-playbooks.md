# Zero-cost automation playbooks

# Three Zero-Cost Automation Playbooks I Actually Run

I used to spend roughly six hours a week on copy-paste work between apps: moving form submissions into a spreadsheet, reposting a blog post to three social accounts, renaming invoice PDFs and filing them. None of it was hard. All of it was expensive in attention, because every context switch cost me the thread I was actually working on.

I fixed it with three playbooks built entirely on free tiers. No paid Zapier, no Make subscription, no VPS. Here they are, with the exact tools, step counts, and the one place each one breaks.

## Playbook 1: Form → Sheet → Acknowledgment Email

**Job:** A prospect fills out a contact form. I want them in my master sheet, tagged, and acknowledged within minutes, without me touching it.

**Stack:** Google Forms (free) → Make (free tier, 1,000 operations/month) → Google Sheets + Gmail.

**Steps:**

1. Form collects name, email, company, message, and a dropdown for "what they want" (consulting, content, other).
2. Make polls the form's response sheet every 15 minutes.
3. A filter routes rows: if the email domain matches a blocklist, skip. If "what they want" is empty, route to a "needs review" tab instead of the main list.
4. Append a row to the master sheet with name, email, company, source, and a "status" column defaulting to "new."
5. Send a templated acknowledgment email from my Gmail, using the first name and the selected topic.

**Cost math:** A submission costs 3 operations (trigger read, sheet append, email send). At 200 submissions a month I use ~600 operations, leaving headroom. If I ever exceed 1,000, Make's next tier is the cost of about two coffees, which is the only money I've ever had to put into this.

**Time saved:** About 40 seconds per submission, which sounds trivial until you realize that's 40 seconds of *interruption*, not 40 seconds of work. The interruption cost is the real saving.

## Play
