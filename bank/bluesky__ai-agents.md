# AI agents

# How I Run My Automated Earning System With AI Agents

I run a small automated earning system built around AI agents. Here is the exact setup I use.

Step 1: Lead capture. I connect a Typeform to a Make scenario. When someone submits, an agent built with the OpenAI Assistant API reads the response and tags the lead by intent.

Step 2: Outreach. The agent drafts a personalized email in Gmail using details from the lead's website and LinkedIn profile. I review the draft and send it myself.

Step 3: Follow-up. If there is no reply in seven days, the agent sends a second message with a different angle.

Step 4: Payment. When a client pays via Stripe, the agent logs the transaction in Airtable and sends a Slack alert to my phone.

My tools are Make, OpenAI Assistant API, Gmail, Stripe, Airtable, and Slack. The system typically produces about three qualified conversations per week from roughly forty form submissions. The agents handle the drafting and logging; I handle the final send and the closing call.

Limitation: The agents sometimes hallucinate details from a lead's website, so I never let an agent send without my approval. That manual review slows things down, but it prevents embarrassing mistakes.
