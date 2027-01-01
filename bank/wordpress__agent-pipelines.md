# Agent pipelines

# Building Reliable Agent Pipelines: A Practitioner's Guide

Last month, I spent three sleepless nights debugging an agent pipeline that was supposed to handle customer support tickets automatically. What I learned wasn't glamorous—it was about building systems that survive real-world complexity, not just theoretical perfection.

## The Core Architecture I Use

My pipeline starts with a simple three-stage flow:

1. **Ingestion Layer**: I use n8n to pull data from multiple sources (webhooks, APIs, file uploads). This runs on a small DigitalOcean droplet with 2GB RAM. The key is keeping this layer lightweight—I've seen teams waste weeks trying to make it perfect when it just needs to move data reliably.

2. **Processing Stage**: Here's where I route data based on type. Support tickets go to one agent chain, sales inquiries to another. I use LangChain's runtimable pipelines with explicit error handling. Each pipeline has a 15-second timeout hard-coded in. This prevents one slow request from choking the entire system.

3. **Output Layer**: Results get written to a PostgreSQL database with proper indexing. I also push important decisions to Slack channels for human oversight. The human-in-the-loop check happens 8% of the time in production—not zero, not 100% automation.

## The One Trade-Off Everyone Ignores

Here's what my architecture doesn't do well: it assumes relatively stable input formats. When a client suddenly starts sending nested JSON with 50 layers of objects, the pipeline breaks. I've built retry mechanisms and format detection, but there's always a lag while I update the ingestion rules. The trade-off is speed and simplicity versus handling completely unpredictable input structures.

I've seen teams try to solve this with complex schema validation upfront, but that just slows everything down. My approach accepts some manual intervention in exchange for faster iteration.

## Tools That Actually Work

- **n8n** for workflow orchestration (free, self-hosted)
- **LangChain** for agent chains (specifically `RunnableParallel` and `RunnableBranch`)
- **PostgreSQL** with JSONB columns for flexible storage
- **Redis** for caching expensive LLM responses
- **Sentry** for error tracking (non-negotiable for me)

## The Debugging Setup That Saves Me

I log every decision point with structured JSON to a separate table. When something goes wrong, I can replay the exact path an agent took by looking at 50 lines of log data. This takes five minutes instead of five hours.

The pipeline runs at about 120 requests per minute with 99.2% success rate. The failures? Usually malformed input or API timeouts—both handled by the retry logic I built after that three-night debugging marathon.

What I tell every team: start simple, add complexity only when you need it, and always plan for human intervention. Perfect automation is a myth; reliable automation with clear failure paths is what keeps systems running.
