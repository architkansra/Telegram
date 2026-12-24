# AI agents

# What Actually Worked When I Built My First AI Agent

I spent about two weeks building an agent that reads my RSS feeds and sends me a summary email. Here's what actually mattered.

The model choice mattered less than I expected. I used Claude and got reasonable results, but the real work was in the tool definitions — giving the agent clean, narrow functions like `fetch_feed(url)` and `send_email(to, subject, body)` instead of one big "do stuff" tool. When I collapsed three tools into one, the agent started hallucinating parameters about 40% of the time.

The other thing: I capped it at 8 tool calls per run. Without that cap, it would loop — fetch, summarize, re-fetch, re-summarize. The cap forced it to commit.

Honest limitation: it still misses nuance. An article about funding cuts to a research program got summarized as "progress in the field" because the agent over-weighted the opening paragraph. I now spot-check roughly one in five outputs by hand.

Still worth it. Saved me around 45 minutes a day of manual skimming.
