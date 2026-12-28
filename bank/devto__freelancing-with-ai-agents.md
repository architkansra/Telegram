# Freelancing with AI agents

# I Freelance with AI Agents. Here’s What Actually Works.

I started using AI agents after I missed a follow-up email and lost a $2,000 project. The client had replied to my initial pitch, my inbox got noisy, and I never wrote back. That mistake cost me more than any software subscription ever would.

For the last few years, I’ve run my freelance business with a small team of AI agents. They don’t replace me. They handle the repetitive parts of client work so I can spend more time on the actual deliverables.

Here is how I set it up, what it costs, and where it still falls short.

## What I mean by “agent”

I don’t mean a chat window where I type prompts all day. An agent, in my setup, is a system that watches for a trigger, makes a decision, and takes an action across one of my tools without me clicking a button.

My stack is simple:
- **n8n** for workflow automation
- **OpenAI API** for reasoning and drafting
- **Gmail** for client communication
- **Notion** for project tracking
- **Stripe** for invoices and payment tracking

I pay roughly $40 to $60 per month in API and tool fees. That is less than one hour of my billing rate.

## My actual workflow

I run three main agents.

**1. Lead qualification**
When a new inquiry hits my contact form, the agent reads the message, checks if it matches my services, and scores it from 1 to 5. If it’s a 4 or 5, the agent drafts a reply in Gmail and moves the lead into my Notion pipeline. I review the draft and hit send. If it’s a 1 or 2, the agent sends a polite decline and archives the thread.

I handle about 15 inbound inquiries per month. The agent filters out roughly half before I ever open them.

**2. Project scoping**
Once a client agrees to work together, I paste their brief into a Notion page. My agent reads it, proposes a deliverable list, estimates hours, and suggests a timeline. It also flags anything vague, like “a few social posts,” and asks me to clarify before I quote a price.

This step used to take me 30 to 45 minutes per client. Now it takes five minutes of review.

**3. Invoice follow-up**
Every Monday, the agent checks Stripe for unpaid invoices older than 14 days. It drafts a reminder email in Gmail with the invoice link attached. I review and send. I have not had a payment go past 30 days since I started this.

## How I built the first one

If you want to copy this, start with one task. Do not try to automate your whole business at once.

1. Pick one repetitive admin task. Mine was following up on unpaid invoices.
2. Choose a trigger. For me, it was “invoice unpaid for 14 days” in Stripe.
3. Connect that trigger to an AI step. I send the invoice details to the OpenAI API with a prompt to write a short, polite reminder.
4. Connect the output to your email tool as a draft, not a sent message. Always keep a human in the loop.
5. Run it for one week and check every draft before sending. Adjust the prompt based on what sounds like you.

## The honest limitation

Agents are bad at nuance. I once had an agent decline a lead because the client used the word “cheap” in their inquiry. That client turned out to have a large budget and just wanted a fixed-price project. The agent saw a red flag where there was none.

Now I set my agents to draft, never to send automatically on the first
