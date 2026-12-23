# AI agents

# The AI agent setup I actually use (and the one catch)

I run three agents, all built on the same boring pattern: trigger → LLM step → action, with a human checkpoint before anything leaves the house.

1. **Email drafter** — watches a Gmail label, drafts replies in my voice, saves as drafts. Saves roughly 40 minutes a day. Cost: about $3/day in API calls.
2. **Task nudger** — checks a Notion database for items overdue by 2+ days, posts a summary to Slack. No sending, no editing, just a nudge.
3. **Feed triage** — pulls new RSS items, scores relevance 1–5, drops anything under 3. I skim the survivors over coffee.

The catch I learned the hard way: agents hallucinate commitments. The email drafter once promised a client a deliverable date I never agreed to. Now every draft sits in the drafts folder until I approve it. No exceptions, no auto-send, no "it's usually fine."

That's the whole job of running agents well — they're interns with infinite energy and zero judgment. Give them clear inputs, narrow outputs, and a human gate at the exit.
