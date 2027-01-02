# AI workflows

# The AI Workflow I Use to Run a One-Person Online Business

I used to spend two hours every morning copying text between ChatGPT, my email, and my website editor. It was tedious, and it capped how much I could earn because I was trading minutes for dollars. I rebuilt my business around AI workflows, and now I handle the same volume in roughly twenty minutes. Here is exactly how I set it up, what tools I use, and where it still falls short.

## My core stack

I run everything through four connected layers:

- **Capture:** Notion and Tally forms
- **Processing:** Make (formerly Integromat) and the OpenAI API
- **Storage:** Google Sheets and Airtable
- **Delivery:** Gmail, WordPress, Substack, and Stripe

I do not rely on a single "AI tool." I connect models to my actual business logic using automation glue. That distinction matters. A chatbot writes text; a workflow moves that text into the right place at the right time without me touching it.

## Workflow 1: Content pipeline from idea to published

This is my highest-leverage workflow. It takes a raw idea and turns it into a long-form article, a newsletter issue, and three social posts.

**Step 1: Capture.** I drop a headline and three bullet points into a Notion database. A Make scenario watches that database for new entries.

**Step 2: Draft.** Make sends the prompt to the OpenAI API with a system instruction I wrote once and refined over months. It returns a 1,200-word draft into a Google Doc. I do not publish unedited AI text. I spend ten minutes reviewing, adding one personal example, and checking links.

**Step 3: Distribute.** Once I change the Notion status to "Ready," Make pushes the draft to WordPress as a scheduled post, copies a condensed version to Substack, and writes three Twitter/X threads into a separate Notion table for manual review.

**Numbers:** This used to take me four hours per article. Now it takes twenty minutes of human time. I publish twice a week instead of once every two weeks, and my output has roughly tripled without hiring anyone.

## Workflow 2: Client onboarding and invoicing

When a new client fills out my Tally intake form, Make triggers a chain that used to require five separate emails.

1. Make creates a client folder in Google Drive.
2. It adds the client to an Airtable CRM with a unique ID.
3. It sends a welcome email through Gmail with a Calendly link and a Stripe payment link.
4. It logs the invoice in a Google Sheet that reconciles with Stripe automatically.

**Numbers:** Onboarding dropped from forty-five minutes of back-and-forth to about ninety seconds. I have not lost a client to slow follow-up since I built it.

## The honest limitation

These workflows are not passive income. They are "less active" income. When Make updates its module, when an API key expires, or when WordPress changes its webhook behavior, a workflow breaks. I spend Saturday mornings fixing broken connections. If you hate maintenance, you will hate this. The trade-off is that I trade occasional debugging for not doing repetitive copy-paste work every day.

## How to start without breaking everything

Pick one repetitive task you do at least twice a week. Map every step on paper. Automate only the movement of data between tools you already use. Do not try to build the full system at once. I started with just the content draft step and added distribution three months later. The goal is not to remove yourself from the business; it is to remove the parts that feel like data entry.
