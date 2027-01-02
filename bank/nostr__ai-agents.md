# AI agents

# What I Actually Learned Running an AI Agent Across Three Workflows

I built my first agent to handle inbox triage. It read incoming messages, classified them into five buckets (urgent, client, billing, spam, other), and drafted replies for the first three. Setup took about four hours: an OpenAI-compatible endpoint, a small Python script, and a cron job running every fifteen minutes.

The first thing I noticed: the agent was fast but wrong in subtle ways. It filed a billing dispute under "urgent" because the word "overdue" appeared. I added a two-step check — classify first, then verify against a short rules list. Accuracy on my sample of 200 messages went from roughly 78% to 94%.

Second workflow: research summaries. I pointed the agent at a folder of PDFs and asked for a one-page brief per document. Output was readable but bloated. I fixed it by capping summaries at 180 words and forcing three bullet points: what it is, why it matters, what to do next. That constraint alone cut reading time in half.

Third workflow: code review comments on pull requests. This one needed the most guardrails. The agent would invent issues that weren't there. I limited it to flagging only patterns present in a checklist I maintain (unused imports, missing error handling on network calls, hardcoded secrets). False positives dropped from about a dozen per PR to two or three.

The trade-off I live with: every guardrail adds latency and cost. The agent now makes two to four model calls per task instead of one. Spend runs around $40 versus $9 when it was naive. I accept that because the alternative is me doing the work by hand.

If you're starting out, my advice is boring: pick one repetitive task, write the evaluation criteria before you write the agent, and measure accuracy on a regular cadence. Agents are not autonomous colleagues. They are fast juniors who need a checklist and a second pass.
