# AI agents

# My AI Agent Handles Lead Qualification While I Sleep

I run a small automated funnel that sells digital templates. For a long time, I spent two hours every morning manually replying to inquiry emails and booking calls. It ate my production time.

I built an agent that watches my inbox, reads new messages, and decides if the sender is a serious buyer or just browsing. It uses n8n to connect Gmail to OpenAI's Assistant API. If the agent detects buying intent—keywords like "pricing," "invoice," or "how to pay"—it drafts a reply with my Calendly link and a payment stub. If it's a general question, it sends a FAQ auto-reply and tags the thread for me to review later.

Here is the exact flow:

1. New email arrives in Gmail.
2. n8n triggers and passes the body to the Assistant API.
3. The agent classifies intent: buyer, curious, or spam.
4. Buyer gets a draft reply in my inbox for one-click send. Curious gets the FAQ. Spam gets archived.
5. I review the buyer drafts and hit send. Takes me five minutes instead of two hours.

The agent handles about 40 messages a day. I only personally write# My AI Agent Handles Lead Qualification While I Sleep

I run a small automated funnel that sells digital templates. For a long time, I spent two hours every morning manually replying to inquiry emails and booking calls. It ate my production time.

I built an agent that watches my inbox, reads new messages, and decides if the sender is a serious buyer or just browsing. It uses n8n to connect Gmail to OpenAI's Assistant API. If the agent detects buying intent—keywords like "pricing," "invoice," or "how to pay"—it drafts a reply with my Calendly link and a payment stub. If it's a general question, it sends a FAQ auto-reply and tags the thread for me to review later.

Here is the exact flow:

1. New email arrives in Gmail.
2. n8n triggers and passes the body to the Assistant API.
3. The agent classifies intent: buyer, curious, or spam.
4. Buyer gets a draft reply in my inbox for one-click send. Curious gets the FAQ. Spam gets archived.
5. I review the buyer drafts and hit send. Takes me five minutes instead of two hours.

The agent handles about 40 messages a day. I only personally write replies to roughly eight of them. The rest are drafted, tagged, or archived without me opening the thread.

One honest limitation: the agent occasionally misreads a hesitant buyer as "just curious," so I still scan the curious tag once a day to make sure I am not leaving money on the table. Automation saves time, but it does not replace judgment.
