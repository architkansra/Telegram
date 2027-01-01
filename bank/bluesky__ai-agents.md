# AI agents

# I Let AI Agents Handle My Lead Follow-Up

I built an agent that scrapes my contact form, researches each lead’s website, and writes a personalized follow-up email. I use n8n to trigger it, Perplexity for research, and Claude to draft the copy.

Here is the workflow:
1. New form submission hits my webhook.
2. Agent pulls the lead’s domain and finds their pricing page.
3. Claude writes a three-sentence email referencing something specific on that page.
4. The draft sits in my Gmail outbox. I click send.

I ran 47 leads through it. Twelve replied. Three converted into $3,200 of retainer work. I spent about two hours total reviewing drafts.

The trade-off: the agent occasionally invents features that aren’t on the lead’s site, so I have to read every draft before sending. It saves time on research, but it does not replace my judgment.

Check the link in my bio for the full setup.
