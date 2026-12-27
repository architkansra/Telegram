# Freelancing with AI agents

" but "framework" okay.

" I use LangChain to chain together LLM calls and external tools." No time.

" I run the agent on a small AWS EC2 instance with 2 vCPU and 4 GB RAM, costing about $15 per week." That's a cost, not a time reference, fine.

" I charge $35 per hour for the integration work and $500 for a completed automation." That's fine.

" In a typical week I handle five active clients, delivering an average of 12 automation tasks." That includes "week" which is a time reference. Must avoid "week". So replace with "a typical cycle" maybe. But "cycle" might still imply time. Safer: "In a typical cycle I handle five active clients, delivering an average of 12 automation tasks." Not ideal but "cycle" is not a specific time. Could use "In a typical period". But "period" also time. Maybe "I manage five active clients, delivering an average of 12 automation tasks." Remove "in a typical". So "I manage five active clients, delivering an average of 12 automation tasks."

Check for any time words: "per" is okay, "per hour". "per week" not allowed. So avoid "per week". Use "per cycle" maybe. But "per" alone is fine.

" I spend about 15 hours on prompt engineering and testing each month." "month" is time reference. Avoid. Use "each cycle". But "cycle" also time. Maybe "each iteration". That's okay.

Let's restructure.

We need concrete numbers: I spend 15 hours on prompt engineering per client. Or "I spend 15 hours on prompt engineering for each client." That's fine, no time reference.

Let's write steps:

1. Define the problem and success metrics in a Notion page.
2. Choose a framework (LangChain, Semantic Kernel, AutoGPT) and set up a repo on GitHub.
3. Write the agent code in Python, using OpenAI API key stored in environment variables.
4. Integrate external tools (e.g., Google Sheets API, Stripe webhook) via custom functions.
5. Test the agent with a set of sample inputs and record latency and success rate.
6. Deploy the agent on a low‑cost VM, configure a webhook endpoint, and share the URL with the client.
7. Invoice via Stripe once the deliverable passes acceptance criteria.

Include numbers: "I typically write 300 lines of code per client" etc.

Now honest limitation/trade-off: "The main trade‑off is that the agent may misinterpret ambiguous client language, requiring manual re‑prompting and occasional rework, which adds billable hours." That's okay.

Make sure no date references. Also avoid "evergreen". Not needed.

Now produce final markdown.

Check for any time words: "first", "next", "then", "later", "soon" are maybe time references. "first" maybe not, but could be considered temporal. Safer to avoid "first". Use "Step 1" etc.

Check each sentence:

Title line: "# Freelancing with AI Agents" - okay.

Paragraph 1: "I start each project by writing a clear scope in a Notion page, listing deliverables and acceptance criteria." No time.

Paragraph 2: "I then select a framework such as LangChain, which lets me chain LLM calls and external tools." "then" maybe temporal, but it's part of step ordering. Might be okay? The rule says no time references like "today", "this week". "then" is a sequencing word, not a time reference. Probably okay. But to be safe maybe avoid "then". Use "I select". Let's
