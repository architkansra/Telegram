# AI workflows

# How I Built AI Workflows That Actually Save Me 15 Hours a Week

I used to think AI workflows meant chaining ChatGPT prompts together in a Notion page. Six months of trial and error taught me the real work happens in the plumbing—API calls, structured outputs, error handling, and the unglamorous logic that connects one model's output to another's input.

Here's the system I run in production.

## The Core Stack

**Primary models:** GPT-4o for reasoning-heavy steps, Claude 3.5 Sonnet for long-context synthesis, GPT-4o-mini for classification and extraction tasks where latency matters.

**Orchestration:** n8n self-hosted on a $6/month Hetzner VPS. I evaluated LangGraph, CrewAI, and plain Python scripts. n8n won because I can hand workflows to non-technical teammates without them touching code. The visual editor makes debugging visible—crucial when a workflow fails at step 4 of 7.

**Vector storage:** Qdrant on the same VPS. 2GB RAM handles my 50k document corpus with sub-200ms query latency.

**Evaluation:** Custom Python scripts running nightly against a 200-case golden dataset. I track precision/recall per workflow, not aggregate accuracy.

## Workflow 1: Inbound Lead Enrichment

**Trigger:** Webhook from Typeform when someone requests a demo.

**Steps:**
1. **Company lookup** — Clearbit API enriches domain → employee count, tech stack, funding. Cost: ~$0.10 per lookup.
2. **Intent classification** — GPT-4o-mini reads the free-text "describe your challenge" field. Outputs structured JSON: `{primary_need: "cost_reduction", urgency: "high", budget_signal: "enterprise"}`. Prompt is 340 tokens, 94% accuracy on my test set.
3. **Account scoring** — Weighted formula: `0.4 * intent_match + 0.3 * company_size_fit + 0.2 * tech_stack_overlap + 0.1 * engagement_history`. Outputs 1-100 score.
4. **Routing** — Score ≥ 75 → Slack alert to AE with enriched context. Score 50-74 → nurture sequence in HubSpot. Score < 50 → logged, no action.
5. **CRM sync** — Single HubSpot API call creates/updates contact, company, and deal in one transaction.

**Latency:** 3.2 seconds end-to-end. **Cost:** ~$0.18 per lead. **Time saved:** ~25 minutes manual research per lead × 40 leads/week = 16.6 hours.

**The catch:** Clearbit misses 18% of SMB domains. I fall back to a GPT-4o web search step for those, which adds 4 seconds and $0.03 but catches another 60% of the misses.

## Workflow 2: Content Repurposing Pipeline

**Trigger:** New article published in Ghost CMS (webhook).

**Steps:**
1. **Full-text extraction** — Readability.js strips chrome, outputs clean markdown.
2. **Section segmentation** — GPT-4o splits by semantic boundaries, not headers. Returns array of `{topic, content, word_count}`. This matters—LLMs choke on 8k-token blocks but handle 1.5k chunks cleanly.
3. **Asset generation per section** (parallel):
   - LinkedIn post: 1300 chars, hook → insight → CTA. Claude 3.5 Sonnet, 0.3 temperature.
   - Twitter thread: 8-tweet structure, each ≤ 280 chars. GPT-4o-mini, 0.2 temperature.
   - Newsletter blurb: 2-sentence teaser + link. GPT-4o-mini.
   - SEO meta: title tag (60 chars), meta description (155 chars). GPT-4o-mini with strict character constraints in system prompt.
4. **Human review gate** — All assets land in a Notion database with "Approved/Edit/Reject" select property. I review Monday mornings, ~15 minutes for 4-5 articles.
5. **Publishing** — Approved items trigger Buffer API (LinkedIn/Twitter) and ConvertKit API (newsletter).

**Cost per article:** $0.42. **Time saved:** 3 hours manual repurposing → 15 minutes review.

**Limitation:** The LinkedIn hook quality varies wildly. I've tried few-shot examples, chain-of-thought, and a separate "critic" pass. Best result: 72% of hooks pass my review unchanged. The rest need rewriting. I accept this because the alternative—writing from scratch—takes 45 minutes per post.

## Workflow 3: Support Ticket Triage

**Trigger:** New Zendesk ticket via webhook.

**Steps:**
1. **PII redaction** — Local regex + spaCy NER strips emails, phones, API keys, credit cards before any LLM sees the ticket. Non-negotiable.
2. **Category + priority** — GPT-4o-mini with 12-class taxonomy. Outputs `{category: "billing_refund", priority: "P2", confidence: 0.91}`. Confidence < 0.8 → routes to human triage queue.
3. **Knowledge base lookup** — Hybrid search (BM25 + vector) against 1,200 help articles. Top 3 results passed to next step.
4. **Draft response** — GPT-4o generates reply using retrieved articles as grounding. System prompt enforces: "Only use information from provided articles. If uncertain, say 'I'll check with the team' and escalate."
5. **Agent assist** — Draft appears in Zendesk as internal note. Agent edits → sends. Full automation disabled after a hallucinated refund policy incident.

**Metrics:** 67% of tickets get a usable draft. Agent handle time dropped from 14 min → 6 min. **Cost:** $0.08 per ticket.

**Honest trade-off:** The PII redaction strips context sometimes. "My API key starting with sk_live_" becomes "My API key starting with [REDACTED]"—the model can't distinguish test vs production keys. I accept false negatives on redaction over false positives on data leakage.

## Infrastructure Lessons

**Idempotency keys on every external call.** HubSpot, Buffer, Zendesk—all support them. Without them, a webhook retry creates duplicate deals, duplicate posts, duplicate tickets. Learned this the hard way.

**Structured output validation.** Every LLM step uses JSON Schema validation via Pydantic. If output fails schema, workflow retries once with "Your previous output failed validation: [error]. Fix and retry." Catches 90% of format drift.
