# Agent pipelines

# Building Agent Pipelines That Don't Collapse Under Their Own Weight

I spent six months last year debugging a pipeline that worked perfectly in testing but fell apart the moment real traffic hit it. The problem wasn't the agents—it was the plumbing between them.

## What an Agent Pipeline Actually Is

An agent pipeline chains multiple specialized agents together, where each agent's output becomes the next agent's input. Think of it like a factory assembly line, except the "parts" are text, structured data, or function calls, and the "workers" are LLMs with specific prompts, tools, and memory configurations.

My current production pipeline runs four stages:

1. **Classifier** — Routes incoming requests to the right specialist (billing, technical, account, other)
2. **Context Builder** — Pulls relevant docs from Pinecone, formats conversation history, constructs the prompt
3. **Specialist** — The actual problem-solving agent with tool access (refund API, account lookup, knowledge base)
4. **Validator** — Checks the response against policy rules, formats for the channel (chat, email, SMS)

Each stage is a separate LangChain runnable with its own prompt template, model parameters, and error handling.

## The Architecture That Survived Load Testing

```
Request → Classifier (gpt-3.5-turbo, temp=0) 
        → Context Builder (retrieves top-5 chunks, 2k token budget)
        → Specialist (gpt-4-turbo, temp=0.3, 4 tools)
        → Validator (gpt-3.5-turbo, structured output schema)
        → Response
```

Key numbers from our load test at 200 concurrent users:
- **P95 latency**: 3.2 seconds end-to-end
- **Error rate**: 0.8% (mostly validator rejections, not failures)
- **Cost per resolution**: $0.034 average

The classifier uses a 12-example few-shot prompt that I refined over three weeks. It handles 94% of routing correctly. The 6% it misses get caught by the validator, which sends them back to the classifier with a "retry with different category" signal—max two retries before human escalation.

## Where Pipelines Usually Break

**Context window pressure.** The context builder pulls 5 chunks at ~400 tokens each, plus conversation history (capped at 8 turns), plus the specialist's system prompt (~1,200 tokens). That's ~4,500 tokens before the specialist even generates. On gpt-4-turbo's 128k window this is fine, but on 3.5-turbo's 16k it leaves almost no room for the actual response. I learned this the hard way when a customer pasted a 3,000-token error log and the pipeline silently truncated the specialist's instructions.

**Cascading failures.** If the classifier misroutes, the context builder pulls irrelevant docs, the specialist hallucinates confidently, and the validator—trained on correct outputs—flags the hallucination as a policy violation. The request bounces between stages until it hits the retry limit. We added a "confidence threshold" on the classifier: anything below 0.82 goes straight to human review. This added 12% to human queue volume but cut cascading failures by 87%.

**State management.** Early versions passed the entire conversation object between stages. Stage 3 would modify it, stage 4 would read the modification, and debugging became impossible. Now each stage receives an immutable input and returns a new object. The pipeline orchestrator (a simple Python class) handles the passing. This added ~15ms overhead per stage but made replay debugging trivial.

## The Tool That Saved Us

LangSmith tracing. Not sponsored—just practical. Every pipeline run gets a trace ID logged to our database. When a customer complains "the bot gave me wrong info," I pull the trace, see exactly which chunk the retriever pulled, what the specialist generated, and why the validator passed it. Without this, debugging a 4-stage pipeline is guessing in the dark.

We also log the classifier's confidence scores, retriever similarity scores, and validator pass/fail reasons to a Postgres table. A daily cron job aggregates these into a dashboard. Last month it caught a drift: the "billing" category confidence dropped from 0.91 to 0.73 over two weeks because Stripe changed their invoice format and our few-shot examples didn't cover the new fields.

## One Honest Trade-off

**Latency vs. quality.** The validator stage adds 800-1,200ms. We could skip it and drop P95 to ~2 seconds, but we'd lose the policy enforcement that prevents the specialist from promising refunds we can't honor, or citing deprecated API endpoints. For our use case (B2B SaaS support), the latency cost is worth the risk reduction. If you're building a consumer chatbot where speed matters more than precision, you might make the opposite call—and that's fine, as long as it's deliberate.

## What I'd Do Differently Next Time

Build the validator first. Write the policy rules as executable checks (regex for "no refund promises," schema validation for required fields, function calls to verify API endpoints exist). Then build the specialist to satisfy those checks. We did it backward—built a clever specialist, then tried to constrain it with a validator that became a patchwork of prompts. The validator-as-spec approach forces clarity upfront.

Also: invest in synthetic test generation earlier. We have 200 hand-crafted test cases. A script that generates 5,000 variations (typos, missing context, adversarial injections, multi-issue requests) would have caught the Stripe invoice drift before customers did.

---

The pipeline isn't magic. It's prompt engineering, retrieval tuning, error handling, and observability wired together with disciplined interfaces. Treat each stage like a microservice: clear contract, independent deployability, dedicated monitoring. The agents are the easy part. The plumbing is where the work lives.
