# AI agent workflows

# I Built a 4-Step AI Agent Workflow That Handles My Weekly Research — Here's the Exact Setup

The moment I stopped treating AI like a chatbot and started treating it like a junior researcher with a checklist, my output changed. Not slightly. I went from spending roughly six hours a week on competitive research to under ninety minutes. The difference wasn't the model. It was the workflow around it.

Here's the system I run, the tools I use, and the one place where it still bites me.

## The Problem With "Just Ask ChatGPT"

Most people's AI workflow is: open a chat, type a question, get an answer, close the tab. That works for one-off questions. It falls apart the second you need consistency, traceability, or anything that runs longer than a single prompt-response cycle.

I tried that approach for about three months. The results were inconsistent because context drifted. I'd ask for a competitor price comparison on Monday, get a clean table. Ask the same thing Thursday, get a different format, different assumptions, and occasionally hallucinated prices. I had no way to audit what happened between sessions.

The fix was breaking the work into discrete steps with explicit inputs and outputs, each handled by a specialized agent configuration.

## The 4-Step Workflow

I run this in Claude Code with a set of prompt templates I keep in a folder called `agent-playbook/`. Total setup time was about two hours. Here's the structure.

### Step 1: Gather (The Collector Agent)

**Input:** A list of 8-12 competitor URLs or company names in a plain text file called `targets.txt`.

**Task:** Pull pricing pages, feature lists, and changelog entries. Save each as a separate markdown file in `raw/`.

**Prompt template:**
```
You are a data collector. Read targets.txt. For each company:
1. Fetch their pricing page and extract tiers, prices, and limits.
2. Fetch their changelog or blog index. Pull entries from the last 90 days.
3. Save results as raw/{company-slug}.md with frontmatter: company, date_fetched, source_urls.

Do not summarize. Do not interpret. Only extract and structure.
```

**Why this matters:** The instruction "do not summarize" is critical. If you let the agent summarize at this stage, you lose the raw data you need for later steps. I learned this the hard way when I asked for summaries in step 1 and then couldn't verify a pricing claim in step 3.

### Step 2: Normalize (The Structurer Agent)

**Input:** All files in `raw/`.

**Task:** Convert everything into a single JSON file with a consistent schema.

**Prompt template:**
```
Read all files in raw/. Produce normalized.json with this schema:
{
  "company": string,
  "tier_name": string,
  "monthly_price": number | null,
  "annual_price": number | null,
  "key_limits": string[],
  "recent_changes": string[],
  "source_url": string
}

Rules:
- If a field is missing, use null. Never guess.
- If a price is "contact us", set monthly_price to null and note in key_limits.
- Include every tier mentioned. Do not deduplicate across companies.
```

**Output:** One `normalized.json` file, usually 40-60 entries for my 10 competitors.

**Time saved here:** Manual normalization used to take me 45 minutes. The agent does it in about 90 seconds. I still spot-check 3-4 entries, which takes 5 minutes.

### Step 3: Analyze (The Analyst Agent)

**Input:** `normalized.json` plus a `context.md` file where I write my own notes (product positioning, target customer, pricing philosophy).

**Task:** Generate a comparison matrix and identify gaps.

**Prompt template:**
```
You are a pricing analyst. Given normalized.json and context.md:

1. Build a markdown comparison table: rows = companies, columns = our tier + their equivalent tier, price delta, key feature gaps.
2. Identify 3 pricing moves competitors made that we haven't matched.
3. Identify 1 area where we are clearly ahead and should emphasize.
4. Flag any data that looks suspicious (e.g., prices that seem outdated or tiers that don't match).

Output as analysis.md.
```

**The context.md file is the secret weapon.** It's 200-300 words of my own strategic thinking. The agent uses it to frame the analysis against *our* position, not generic best practices. Without this file, I get generic "competitor X is cheaper" observations. With it, I get "competitor X dropped their mid-tier by 20% but removed API access — this creates an opening for us in the developer segment."

### Step 4: Report (The Writer Agent)

**Input:** `analysis.md`.

**Task:** Produce a one-page executive summary.

**Prompt template:**
```
Convert analysis.md into a 400-word executive summary for a product team.
Structure:
- 3 bullet points: biggest market shifts
- 1 paragraph: our positioning recommendation
- 1 paragraph: risks if we do nothing
- 3 bullet points: specific action items with owners

Tone: direct, no hedging. Use numbers from the data, not vague qualifiers.
```

**Output:** `report.md`, usually 350-450 words. I paste this into Slack. Total reading time for the team: under two minutes.

## The Orchestration Layer

I run the four steps sequentially using a simple bash script:

```bash
#!/bin/bash
set -e
echo "Step 1: Gathering..."
claude --prompt-file agent-playbook/collector.txt
echo "Step 2: Normalizing..."
claude --prompt-file agent-playbook/structurer.txt
echo "Step 3: Analyzing..."
claude --prompt-file agent-playbook/analyst.txt
echo "Step 4: Reporting..."
claude --prompt-file agent-playbook/writer.txt
echo "Done. Check report.md"
```

The `set -e` flag means if any step fails, the script stops. I've had step 2 fail twice — once because a raw file had malformed markdown, once because the JSON schema was too large for the context window. Both times, the script halted and I fixed the input before continuing.

**Total runtime:** About 4-6 minutes end to end. The slowest part is step 1 (fetching), which depends on site speed.

## The Honest Limitation

Here's where it still breaks: **the Collector agent cannot handle JavaScript-render
