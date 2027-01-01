# AI agents

# How I Use AI Agents to Handle Repetitive Online Tasks

I run a small automated earning setup, and the biggest shift came when I stopped using simple bots and started using AI agents. Unlike a static script, an agent can decide the next step based on what it finds.

Here is my exact workflow:

1. I set a goal in plain language, like "find affiliate programs in the pet niche, check their commission rates, and save the top five to a spreadsheet."
2. I use an agent framework connected to a browser tool and a search API.
3. The agent runs through search results, opens pages, extracts numbers, and writes them to a Google Sheet via Make.
4. I review the output before anything goes live.

Specifics: I spend about $18 a month on API calls for this agent. It handles roughly 40 research tasks per week. The setup took me one afternoon to build and two days to tune so it stops looping on error pages.

The trade-off: agents are not set-and-forget. They can hallucinate a URL, get stuck in a redirect loop, or misread a table, so I always spot-check the final sheet before I act on the data.

If you are already automating pieces of your online income, adding an agent layer lets you delegate the decision-making, not just the clicking.
