# AI agents

# The AI Agent I Actually Use Weekly: A 3-Step Support-Email Triage

I spent two months building an agent that "researches and drafts replies to every customer email." It was impressive and useless. What stuck is smaller: a triage agent that sorts incoming support emails into three buckets before I touch them.

Here's the setup, in case it saves you the same dead end.

**The stack.** A single LLM call per email (I use Claude Sonnet, ~$0.002/email), triggered by a Zapier "New Email" hook. The prompt asks for one JSON object: `bucket` (urgent / needs-reply / ignore), `reason` (one sentence), `suggested_action`. Total runtime ~4 seconds. No tools, no browsing, no memory — just classification.

**The three buckets.** Urgent = refund requests, angry tone, or anything with a dollar figure. Needs-reply = product questions I can answer in two sentences. Ignore = newsletters, automated receipts, and the "did you get my last email?" follow-ups that already have a prior thread. That last bucket alone cut my inbox time by roughly 40%.

**The honest part.** It misclassifies about 6% of emails, and the failure mode is consistent: sarcasm and very polite complaints ("I'm sure this is just me, but...") get labeled ignore. I compensate with a daily 5-minute review of the ignore bucket. I have not let the agent send anything on my behalf — drafting is where the risk lives, and I'd rather spend 30 seconds writing a real reply than apologizing for a hallucinated one.

The trade-off: I gave up the "magic" fully-automated reply agent, and I'm fine with it. Classification is boring, reliable, and measurable. That's the bar I now hold every agent idea to.
