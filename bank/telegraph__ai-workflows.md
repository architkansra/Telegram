# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most created more work than they eliminated. The workflow I settled on isn't flashy, but it handles the repetitive cognitive load that used to eat my Tuesday and Thursday afternoons.

## The Problem I Was Actually Trying to Solve

Not "AI automation" in the abstract. I needed to process 40-50 inbound client briefs per month, extract requirements, draft initial project plans, and route them to the right team members. Each brief took 25-35 minutes of reading, note-taking, and formatting. That's 17-29 hours monthly on work that required judgment but not creativity.

## The Stack That Stuck

**Input layer:** Gmail filters → Zapier → Google Sheets (structured intake)
**Processing:** Claude 3.5 Sonnet via API (prompt template v4.2, 2,800 tokens average)
**Output routing:** Notion database with custom properties → Slack notifications to project leads
**Review gate:** Manual approval step in Notion before client-facing delivery

Total monthly cost: ~$180 (API calls + Zapier Pro + Notion Team). Replaces ~$3,400 in contractor hours at my old rate.

## The Prompt Template That Works

I went through 47 iterations. The current version:

```
You are a senior project manager extracting structured data from client briefs.
Return ONLY valid JSON matching this schema:
{
  "project_name": "string",
  "client": "string",
  "budget_range": "enum: [under_10k, 10k_25k, 25k_50k, 50k_100k, 100k_plus]",
  "timeline_weeks": "integer",
  "deliverables": "array[string]",
  "tech_stack": "array[string]",
  "risk_flags": "array[string]",
  "priority": "enum: [low, medium, high, urgent]",
  "assigned_lead": "string (match to: Sarah, Mike, Priya, James)"
}

Brief text: {{brief_content}}
```

Key constraints that took weeks to discover:
- Explicit enum values prevent hallucinated categories
- "Return ONLY valid JSON" eliminates conversational filler
- The assigned_lead mapping requires a maintained lookup table (I update it quarterly)

## The One Honest Trade-off

This workflow fails on briefs under 200 words or over 3,000 words. Short ones lack context for risk assessment; long ones exceed the context window after the intake sheet metadata gets appended. I route those manually—about 8% of volume. Could fix it with chunking and synthesis, but the marginal return doesn't justify the complexity.

## The Metrics I Track

- **Extraction accuracy:** 94% on first pass (measured against manual review of 200 samples)
- **Revision rate:** 12% of outputs need human edits before client delivery
- **End-to-end latency:** 3.2 minutes from email arrival to Notion card ready for review
- **False positive routing:** 3% assigned to wrong lead (down from 18% in v1)

## What I'd Tell My Past Self

Don't start with the LLM. Start with the spreadsheet. Define your schema. Clean your historical data. Build the routing logic in deterministic code first. The model is just the parser—everything around it determines whether the system survives contact with reality.

The workflow isn't done. It's just stable enough that I stopped noticing it.
