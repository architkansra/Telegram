# AI agents

# How I Actually Use AI Agents Day to Day

I stopped calling things "AI agents" loosely. An agent, to me, is a loop: observe state → pick a tool → act → check result → repeat until done. Most "agents" people ship are just that loop with a system prompt and 3-5 tools. That's enough for real work.

---

My daily setup: one agent reads my inbox, classifies by urgency (1-5), drafts replies in my voice, and only flags the ones scoring 4+. It processes ~40 emails in ~90 seconds. Tools: IMAP read, a small classifier, a drafting prompt with 3 past replies as style anchors.

---

The honest trade-off: it saves me ~35 minutes a day, but I still review every draft. Twice it has agreed to a meeting I didn't want and once it softened a price quote. Agents are great at triage, dangerous at commitment. Keep a human on the send button.
