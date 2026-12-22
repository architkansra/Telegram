# Freelancing with AI agents

# How I Built a $4,200/Month Freelance Pipeline Using AI Agents (And Where It Still Falls Short)

I used to spend six hours writing a single blog post for clients. Now I spend ninety minutes reviewing what my agent pipeline produces. The difference isn't magic—it's a specific system I refined over eight months of trial and error.

## The Stack That Actually Works

**Research Agent**: Perplexity Pro ($20/month) configured with a custom prompt that pulls competitor headlines, Reddit pain-point threads, and Google "People Also Ask" data into a structured brief. I feed it the client's URL and target keyword. It returns a JSON file with 15-20 data points.

**Outline Agent**: Claude 3.5 Sonnet via API ($0.003 per 1K tokens). My prompt includes the client's brand voice doc (2 pages max), the research JSON, and a template structure. It outputs a detailed outline with H2s, H3s, bullet points for each section, and suggested statistics with source placeholders.

**Drafting Agent**: Same Claude instance, different prompt. Takes the approved outline, writes 2,000-2,500 words in the client's voice. I've tuned the temperature to 0.3—high enough for flow, low enough to stop hallucinating case studies.

**Editing Agent**: A second Claude call with a strict editing prompt: "Check every claim against the research JSON. Flag unsourced statistics. Cut fluff. Enforce active voice. Return track-changes format." This catches about 60% of the issues I used to find manually.

**Final Polish**: Me. Thirty minutes reading aloud, fixing tone misses, adding the one personal anecdote or client-specific insight no agent can fake.

## The Numbers

| Task | Before Agents | After Agents |
|------|---------------|--------------|
| Research | 90 min | 12 min |
| Outline | 45 min | 8 min |
| First draft | 180 min | 22 min |
| Editing | 60 min | 18 min |
| **Total** | **~6.25 hrs** | **~1 hr** |

At my $150/article rate (mid-tier B2B SaaS), that's $1,500/hour effective rate on production time. I handle 12-14 articles monthly across four retainer clients. Gross: $4,200-$5,000. Net after API costs (~$45/month) and Perplexity: ~$4,100.

## The Prompt Architecture That Matters

Most people overcomplicate prompts. Mine follow a pattern:

```
ROLE: You are a senior B2B tech content strategist with 10 years writing for [specific vertical].
CONTEXT: Client sells [product]. Audience: [title], [company size], [pain point]. Voice: [3 adjectives + 1 negative constraint].
INPUT: [research JSON / outline / previous draft]
OUTPUT FORMAT: [exact structure needed]
CONSTRAINTS: [bullet list: no markdown, UK spelling, max 25 words/sentence, etc.]
EXAMPLES: [2-3 before/after pairs showing the exact transformation wanted]
```

The examples are the lever. I keep a Notion database of 40+ before/after pairs per client. When an agent drifts, I add a new example pair. Drift stops.

## Where This Breaks

**Thought leadership pieces fail.** If a client wants "our CEO's perspective on the future of Kubernetes networking," agents produce competent generic sludge. I've tried fine-tuning on the CEO's past interviews. Still fails. The insight density is too low. I write these myself—usually 2-3 per month per client.

**Technical accuracy on niche topics.** My agents once confidently invented a PostgreSQL configuration parameter that doesn't exist. The editing agent missed it because the research JSON didn't cover that specific module. Client caught it in review. Now I run a "technical fact-check" pass on anything involving specific syntax, API parameters, or version-dependent behavior.

**Brand voice drift over long engagements.** After 20+ articles, the agent starts mimicking its own output rather than the client's actual voice. I refresh the voice doc and example pairs quarterly. Still catches me off guard sometimes.

## The Client Conversation

I don't hide the AI usage. My proposal includes: "Production uses an AI-assisted pipeline with human review at outline and final stages. You're buying the output quality and my editorial judgment, not my typing speed."

Two prospects walked. Twelve stayed. The ones who stayed care about: consistency, turnaround, and whether the content ranks. They don't care how the sausage gets made.

## What I'd Tell My Past Self

Start with one client. Build the pipeline for their specific voice and vertical. Don't try to build a universal agent—it produces universal garbage. The prompt examples database is more valuable than the model choice. And keep writing the hard pieces yourself. That's where your actual value lives.

---

*API costs assume ~150K tokens/month across research, outline, draft, and edit passes. Your mileage varies by article length and model choice.*
