# AI agents

# I Run AI Agents on a Leash

I run three AI agents on a fixed loop. One pulls pricing from vendor sites, one drafts outreach emails, and one logs support tickets into a Google Sheet. My stack is n8n for orchestration, Claude for reasoning, and Browserbase for headless browsing. The whole thing costs roughly $14 a month in API credits.

Each agent has a kill switch: if it hits the same error five times in a row, it stops and sends me the log. That rule stopped a runaway loop that was burning credits on empty pages.

The trade-off is oversight. Agents still invent API fields and misread dropdown menus, so I review every output before it goes live.
