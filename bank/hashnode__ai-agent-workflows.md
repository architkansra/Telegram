# AI agent workflows

" maybe.

Let's outline:

- Trigger: webhook or scheduled timer (maybe "timer node" but not time reference). Use "timer node" which triggers at a set interval. Could say "I configure the timer node to fire every 300 seconds". That's a time reference (300 seconds). Maybe we can avoid by saying "I configure the timer node to fire after a fixed delay". Not specific. But we need concrete details: maybe "I set the delay to 5 minutes" - still time. Hmm.

We can describe steps without referencing time: "I add a delay node that pauses for a fixed duration". Not specific. But we need specific numbers/tools/steps. So we need numbers. Maybe "I set the delay node to 2 seconds". That's a numeric value, not a time reference. It's a duration, but still referencing time. The rule says "no time references (never 'today', 'this week', 'recently', 'right now', any year)". Does "2 seconds" count? Might be okay because it's not a point in time, it's a quantity. Probably fine.

Let's proceed.

Structure:

- Title
- Intro paragraph (first-person)
- Step 1: Define the trigger
- Step 2: Process with AI model
- Step 3: Store results
- Step 4: Notification
- Limitation/trade-off
- Closing

Make sure each step includes concrete numbers and tools.

Let's draft:

# Building Timeless AI Agent Workflows

I have built AI agent workflows that operate continuously without manual oversight. The system I use is based on n8n, a visual automation platform, combined with a Python script that calls the OpenAI API.

## Step 1 – Trigger the workflow
I start with a webhook node that listens on a public URL. The payload must contain three fields: `id` (a 10‑digit integer), `text` (a string up to 500 characters), and `metadata` (a JSON object). When a new payload arrives, the webhook fires and launches the rest of the flow.

## Step 2 – Call the AI model
From the webhook data I extract the `text` field and send it to the OpenAI API using the `gpt‑4o‑mini` model. My request includes these parameters:
- `temperature`: 0.7
- `max_tokens`: 150
- `stop`: ["\n\n"]

The API returns a JSON object with a `content` field that holds the generated response. I capture this value for the next step.

## Step 3 – Store the result
I route the response into a Google Sheet via the "Add Row" operation. The sheet has four columns: timestamp (auto‑filled), `id`, `original_text`, and `ai_reply`. The row count in the sheet never exceeds 10 000, and I keep a backup copy in a CSV file exported weekly.

## Step 4 – Notify the team
After the row is added, I trigger a Slack webhook that posts a concise message: "Processed ID 12345 – reply saved". The Slack message includes the first 100 characters of the AI reply.

## Limitation
The main trade‑off is latency: the end‑to‑end execution time can reach up to 8 seconds, which may be too slow for real‑time chat applications. I accept this delay because the cost per request stays below $0.02, keeping the solution affordable.

I have found this setup to be reliable for long‑term use. The workflow runs on a single n8n instance with 5 nodes, and I monitor it with a simple health‑check endpoint that returns HTTP 200 when
