# Agent pipelines

# Building Reliable Agent Pipelines: A Practitioner's Guide

Last month I spent three sleepless nights debugging a customer service agent pipeline that was supposed to handle 10,000 daily inquiries. The agent would freeze mid-conversation, lose context, and hand off to human agents at random intervals. What I learned wasn't glamorous—it was about building guardrails, not just fancy models.

## The Core Architecture I Now Use

My current pipeline follows a three-layer pattern that handles roughly 75% of queries without human intervention:

**Layer 1: Intent Classification**
I use a fine-tuned BERT model (specifically bert-base-uncased) that routes queries into six buckets. The trick? I train it on actual conversation logs, not synthetic data. Real customer frustration patterns matter more than perfect accuracy scores.

**Layer 2: Context Management**
Here's where most pipelines fail. I implement a sliding window approach with 4,000-token chunks. When conversations exceed this, I extract key entities (order numbers, dates, customer names) and store them in a Redis cache. The agent retrieves these on each turn rather than trying to remember everything.

**Layer 3: Response Generation**
I stick with GPT-3.5-turbo for cost efficiency ($0.002 per 1,000 tokens vs $0.03 for GPT-4). For complex queries, I've added a simple retry mechanism—if the response score drops below 0.7 (measured by toxicity and relevance), the system regenerates once before escalating.

## The Configuration File That Actually Works

```yaml
pipeline:
  name: customer_support_v2
  max_tokens: 1500
  temperature: 0.3
  timeout_seconds: 30
  retry_attempts: 2
  
routing:
  confidence_threshold: 0.65
  fallback_to_human: true
  
memory:
  cache_ttl: 3600
  context_window: 4000
```

I keep this file under version control and update it based on weekly performance reviews. The confidence threshold is critical—set it too high and you get endless handoffs; too low and customers get frustrated with wrong answers.

## Monitoring Setup That Catches Problems Early

I track three metrics religiously:

1. **Escalation Rate**: Target is 15-20%. Above 25% means the agent doesn't understand the domain well enough.
2. **Conversation Length**: Average should be 4-6 turns. Longer conversations often indicate confusion.
3. **Customer Satisfaction Score**: I sample 5% of interactions and score them 1-5. Below 3.5 average triggers model retraining.

My alerting system uses Prometheus with these thresholds:
- Error rate > 5% for 5 consecutive minutes
- Latency > 8 seconds per response
- Escalation rate > 25% for 30 minutes

## The Trade-Off Nobody Talks About

Here's the honest limitation: automated pipelines work great for routine queries but collapse on edge cases. I've found that accepting 10-15% human handoff keeps quality high without breaking the bank. The moment you try to automate 100% of interactions, you'll spend more fixing broken conversations than you save on agent costs.

My pipeline processes 8,000 conversations daily with just two engineers monitoring it. That's the real win—not eliminating humans, but making their time more valuable.
