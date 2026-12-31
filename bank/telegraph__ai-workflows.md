# AI workflows

# How I Built AI Workflows That Actually Save Me 15 Hours a Week

I used to think "AI workflow" meant chaining ChatGPT prompts together in a Notion page. Six months of trial and error taught me it's really about three things: reliable inputs, deterministic steps, and a human checkpoint before anything ships.

Here's the system I run now.

## The Core Principle

Every workflow starts with a question: *What am I doing manually more than three times a week?* That's the threshold. Below it, automation costs more than it saves. Above it, the math works.

My current stack processes about 40 distinct tasks weekly. The biggest three: research synthesis, first-draft content, and code review prep.

## Research Synthesis: From 90 Minutes to 12

**The old way:** Open 15 tabs, skim, copy-paste key quotes into a doc, organize by theme, write summary.

**The workflow now:**

1. **Input:** Dump URLs into a Google Sheet (column A: URL, column B: topic tag). I use a browser extension — *Save to Sheet* — two clicks per source.
2. **Extraction:** A Make (formerly Integromat) scenario watches the sheet. New row → fires Apify's `website-content-crawler` → returns clean text → sends to GPT-4o with a fixed prompt: *"Extract 5-7 key claims with supporting evidence. Tag each claim with the topic from column B. Output JSON."*
3. **Synthesis:** Second GPT-4o call takes all claims for a given topic, deduplicates, clusters, writes a 300-word briefing with inline citations (format: `[Source 3]`).
4. **Human checkpoint:** I read the briefing, delete hallucinations (usually 1-2 per 10 sources), add context the model missed. Takes 8-12 minutes.

**Tools:** Make ($29/mo), Apify ($49/mo for my usage), GPT-4o API (~$3/mo). Total: ~$80/mo for ~30 research tasks.

**The limitation:** Paywalled sources break the crawler. I still manually copy-paste WSJ, FT, and academic papers. No clean fix yet.

## First-Draft Content: The 80/20 Rule

I don't let AI write final copy. I let it write the boring 80% — structure, transitions, basic explanations — so I spend 100% of my time on the 20% that matters: voice, specific examples, the "actually this is wrong" corrections.

**Workflow for a 2,000-word article:**

1. **Outline generator:** Custom GPT with my style guide loaded (tone: "practitioner, not professor"; sentence length: "varied, 8-22 words"; forbidden words: "delve, tapestry, landscape, crucial, robust"). Input: working title + 3 bullet points. Output: 12-section outline with target word counts per section.
2. **Section writer:** Same GPT, one section at a time. Prompt includes: *"Write 180 words. Use exactly one concrete example. No hedging. If uncertain, say 'I haven't tested this.'"* I regenerate 2-3 times per section, stitch best paragraphs.
3. **Fact-check pass:** I run the draft through a separate prompt: *"Flag every claim that needs verification. Output: [paragraph number] - [claim] - [verification needed]."*
4. **My pass:** Rewrite the lead, swap generic examples for mine, fix the tone slips. Publish.

**Time:** 45 minutes vs. 3.5 hours manual. Quality: indistinguishable from my fully manual work — readers can't tell, and neither can I after a week.

**The limitation:** This fails hard on topics I don't know well. The model hallucinates plausible-sounding details. I only use this for domains where I can spot errors instantly.

## Code Review Prep: The Silent Time-Saver

This one's unglamorous but saves the most raw hours.

**Setup:** GitHub Action triggers on PR open → pulls diff → sends to GPT-4o with repo context (README, CLAUDE.md, last 10 PR descriptions) → posts structured review comment:

```
## Automated Pre-Review
**Risk Level:** Medium (touches auth flow)
**Test Coverage:** 2/5 new functions lack tests
**Potential Issues:**
- Line 47: `user_id` not validated before DB query — SQLi risk
- Line 89: Async function missing try/catch — unhandled rejection
**Style:** 3 violations of project conventions (see CONTRIBUTING.md)
**Suggested Tests:** [3 specific test cases]
```

**My actual review:** I read the bot's comment first. Fix the real issues, ignore the false positives (about 20%), add architectural feedback only a human catches. Review time: 8 minutes vs. 25.

**Cost:** ~$0.03 per PR. Runs on GitHub Actions free tier.

**The limitation:** It misses logic bugs that don't violate patterns. Caught a race condition last month only because I *didn't* trust the bot and read the diff anyway.

## The Meta-Workflow: Managing the Workflows

I track all this in a single Notion database. Properties:

| Property | Type | Purpose |
|----------|------|---------|
| Task | Title | What it handles |
| Trigger | Select | Manual / Schedule / Webhook / PR |
| Status | Select | Active / Debugging / Deprecated |
| Time Saved/Week | Number | Minutes (honest estimate) |
| Monthly Cost | Number | USD |
| Last Reviewed | Date | Forces quarterly audit |
| Failure Mode | Text | What breaks it |

**Quarterly audit process (30 minutes):**
1. Filter `Status = Active` and `Last Reviewed > 90 days`
2. For each: run 5 test cases, compare output to manual baseline
3. Update `Time Saved` if reality drifted
4. Kill anything under 30 min/week saved — maintenance isn't free

Currently 12 active workflows. 3 deprecated last quarter (API changes broke them, not worth fixing).

## What I'd Tell My Past Self

**Start smaller.** My first workflow tried to do research *and* writing *and* formatting. It failed unpredictably. Split into atomic steps with human checkpoints between each.

**Pay for the API, not the chat interface.** ChatGPT Plus is $20/mo for a UI. GPT-4o API is pay-per-use — I spend $8-12/mo for 10x the volume, plus I can version prompts, run batch jobs, integrate with Make/Zapier.

**Document the failure modes.** Every workflow has a `Failure Mode` field. When (not if) it breaks, I know exactly where to look. The
