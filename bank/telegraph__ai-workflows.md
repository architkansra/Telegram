# AI workflows

# The AI Workflow That Actually Saved Me Ten Hours a Week

I spent six months running the same experiment before I trusted it enough to recommend it to anyone. The setup is simple, cheap, and almost certainly not what you expect when someone says "AI workflow."

The stack: Claude for drafting and reasoning, a local Ollama instance running Llama 3.1 8B for private classification tasks, n8n on a $6/month VPS for orchestration, and a Google Sheet as the single source of truth. Total monthly cost: about $24. That's $20 for Claude API credits and $4 for the VPS.

Here's the workflow itself. Every inbound email lands in Gmail with a specific label. An n8n webhook catches it, extracts the body, and routes it to Llama for classification: is this a client request, a sales lead, an invoice, a support issue, or noise? The model returns one word. Based on that word, n8n either files it, creates a task in Todoist, drafts a reply in Gmail, or ignores it.

The draft replies are where Claude comes in. Claude writes the actual email text using a system prompt that contains three things: my tone guidelines (short, direct, no exclamation marks, sign off with first name only), a list of my current project commitments so it doesn't promise work I can't do, and a small library of past replies I liked so it mimics my voice. I review every draft before sending. Nothing goes out automatically. I tried full automation once and a client received a reply that promised a delivery date I had no intention of meeting. One embarrassment was enough.

The classification step saves the most time. I receive roughly 60 emails a day. Before this, I spent 45 minutes triaging. Now I spend 12. The math: 33 minutes × 5 days = 165 minutes a week, nearly three hours, recovered from email alone.

The second piece is content drafting. I write a 200-word brief with three points I want to make. Claude produces a 900-word draft. I spend 20 minutes editing it down to 700. Total time per article: 30 minutes instead of 90. Over a week with four articles, that's four hours back.

The third piece is meeting prep. Before any client call, n8n pulls the last five emails with that client, feeds them to Claude with a prompt asking for three risks and two opportunities to raise, and drops a one-page summary into Notion. This takes 90 seconds of my time. Previously I spent 15 minutes searching threads. Small, but it compounds across 12 meetings a week.

The honest limitation: this entire system depends on my willingness to review outputs. The moment I start trusting drafts blindly, quality degrades. I caught Claude inventing a client's budget figure in week three. Llama misclassified an urgent invoice as noise in week six. Both were caught because I still read everything. The workflow doesn't remove me from the loop. It compresses the loop. That distinction matters, because the moment you tell yourself "AI handles it," you've built a liability.

If you want to start, don't build all three pieces. Pick email triage. Run it for two weeks. Measure the minutes. Then decide if the rest is worth building.
