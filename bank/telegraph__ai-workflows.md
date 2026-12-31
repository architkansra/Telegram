# AI workflows

# How I Built an AI Workflow That Handles 80% of My Client Research Without Hallucinating

I used to spend four hours on every new client project just gathering context. Now it takes thirty minutes. Here's the system.

## The Problem Wasn't Speed—It Was Trust

Every AI research tool I tried had the same failure mode: confident fabrication. They'd invent competitors that don't exist, attribute quotes to real people who never said them, and cite URLs that return 404s. I couldn't send that to clients.

So I built a workflow that separates *retrieval* from *synthesis* and adds verification checkpoints at each stage.

## The Architecture

```
Source Collection → Fact Extraction → Cross-Reference → Synthesis → Verification
```

Each stage uses a different model with a different prompt strategy. No single prompt does everything.

### Stage 1: Source Collection (GPT-4o with browsing)

I feed it a structured prompt:

```
Find 15-20 authoritative sources on [topic]. Prioritize:
1. Primary sources (company filings, government reports, peer-reviewed papers)
2. Direct quotes from named executives/experts
3. Data with methodology explained
Exclude: press releases, listicles, content farms, anything behind paywalls I can't access.
Return: URL, title, publication, date, key claim, direct quote if available.
```

The "direct quote" requirement is critical. It forces the model to surface actual text rather than summarizing from memory.

### Stage 2: Fact Extraction (Claude 3.5 Sonnet)

I paste the raw sources into Claude with:

```
Extract every specific, verifiable claim from these sources. Format as:
- Claim: [exact wording]
- Source: [which document]
- Confidence: [high/medium/low based on source quality]
- Verifiable: [yes/no - can this be checked independently?]
```

Claude's larger context window (200k tokens) handles the full source dump. GPT-4o would truncate.

### Stage 3: Cross-Reference (Custom Python + Perplexity API)

This is where most workflows fail. I wrote a script that:

1. Takes every "high confidence, verifiable: yes" claim
2. Queries Perplexity with: `"Verify: [claim]. Provide contradictory evidence if any."`
3. Flags claims where Perplexity finds disagreement or insufficient corroboration
4. Outputs a cleaned claim set with verification status

Cost: about $0.15 per project in API calls. Worth it.

### Stage 4: Synthesis (Claude 3.5 Sonnet again)

Now I feed only the verified claims into a synthesis prompt:

```
Write a 2,000-word research brief for a [client industry] executive.
Structure: Executive Summary → Market Landscape → Competitive Dynamics → Risk Factors → Opportunities → Appendix: Source Table
Rules:
- Every assertion must trace to a specific claim from the verified set
- Use "Source X states..." attribution inline
- Flag any analytical leaps as "Assumption:" not fact
- Include the source table with URLs
```

### Stage 5: Verification (Me, Manual)

I spend 15 minutes spot-checking:
- 5 random citations → click through, confirm quote exists
- 3 key numbers → verify against original source
- 1 contrarian search → "why might [main conclusion] be wrong?"

This catches the 5-10% of errors that slip through. I've never had a client catch something I missed at this stage.

## The Numbers

| Metric | Before | After |
|--------|--------|-------|
| Research time per project | 4 hours | 35 minutes |
| Hallucination rate (client-reported) | ~15% | 0% |
| Source quality (primary vs secondary) | 30/70 | 85/15 |
| Cost per project | $0 | $2.30 API + 15 min my time |

## The Limitation Nobody Talks About

**This workflow fails on emerging topics.**

If a client needs research on a market that didn't exist 18 months ago—say, "AI agent orchestration platforms"—there are no primary sources. No government filings. No peer-reviewed papers. The verification stage returns empty because Perplexity finds nothing to cross-reference.

I've tried lowering the source quality threshold. It produces plausible-sounding briefs that fall apart under scrutiny.

**Workaround:** For emerging topics, I switch to expert interviews (3-5 practitioners, 30 min each) and treat *those transcripts* as my primary sources. The workflow still works—just with human-generated sources instead of published ones. But it adds 3-4 hours back.

## Tools I Actually Use (No Affiliate Links)

- **GPT-4o** (ChatGPT Plus) — browsing for source collection
- **Claude 3.5 Sonnet** (API) — extraction and synthesis
- **Perplexity Pro** (API) — cross-referencing
- **Python + requests** — orchestration script (~200 lines)
- **Notion** — template for the final brief format

Total monthly cost: ~$85 for API usage across 30-40 projects.

## If You Want to Replicate This

Start with just Stages 1, 2, and 5. Manual cross-referencing (searching key claims in Google Scholar, company sites, Wayback Machine) teaches you what the automated version needs to catch. Automate Stage 3 only after you've done it manually ten times.

The prompt templates above are the exact ones I use. Copy them, adjust the source count and word count for your context, and you'll be at 70% of the quality immediately. The last 30% is the verification muscle memory.

---

*I build AI workflows for B2B service firms. This system handles market research, competitive intelligence, and due diligence briefs. It does not do technical code analysis, legal review, or medical literature—that requires different verification chains.*
