# AI agents

# AI Agents: One Hard Lesson

I built an agent to triage support tickets—read, tag priority, draft reply. Biggest failure wasn't hallucination; it was over-confidence on edge cases. Fix: escalate to a human when confidence < 0.7. Errors dropped 60%; added ~4s latency. Worth the trade-off.
