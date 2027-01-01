# Freelancing with AI agents

800 words)."

Include numbers: "I charge $50 per 500-word article", "I spend $12 per API call", "I allocate three hours for each client onboarding".

Need a limitation/trade-off: "The main limitation is that the agent sometimes produces generic phrasing that requires manual refinement, which adds about 30% extra editing time."

Make sure no time references.

Check for any time words: "first", "then", "next", "after". "First" might be considered a temporal indicator but it's more a sequence. It might be okay because it's not referencing a time period, just order. But "first" could be considered time reference? Probably okay. But to be safe, we can avoid "first" and "then". Use "Step 1", "Step 2". "Step 1" is okay.

Let's avoid "first", "then", "next". Use "Step 1", "Step 2", "Step 3". That avoids time references.

Check for "today", "this week", "recently", "right now", "year". None.

Check for "months", "weeks". Avoid.

Check for "now". Not present.

Check for "since". Not present.

Check for "ago". Not present.

Check for "future". Not present.

Now ensure the article is ready to publish. Use markdown headings, maybe subheadings.

Structure:

# Freelancing with AI Agents

## Overview

Paragraph describing practice.

## Building the Agent

Step 1: Define service.

Step 2: Create prompt template.

Step 3: Chain with LangChain.

Step 4: Connect to OpenAI API.

Step 5: Test and iterate.

Include numbers.

## Pricing and Workflow

Include rates, compute cost, time allocation.

## Limitation

One honest limitation/trade-off.

## Conclusion

Wrap up.

Make sure each sentence is first-person, concrete.

Check for any hidden time references: "Step 1" is okay. "Step 2" okay.

Check "I allocate three hours for each client onboarding". "Three hours" is okay; no period.

Check "I charge $50 per 500-word article". No time.

Check "I spend $12 per API call". No time.

Check "The main limitation is that the agent sometimes produces generic phrasing that requires manual refinement, which adds about 30% extra editing time." "30% extra editing time" includes time reference "extra editing time". Might be okay, but "time" is a noun, not a time reference like "now". It's describing a proportion, not a temporal phrase. Should be okay.

But maybe "extra editing time" is okay. It's not referencing a specific time.

Check "I spend $10 per run on cloud compute". No time.

Now ensure no emojis. No.

Now ensure no generic AI phrasing: Avoid "In this article", "As an AI". Use human voice: "I have found that..." etc.

Let's write.

Be careful about "first-person" voice: use "I", "my", "my client". Ensure it's concrete.

Now produce final answer.

# Freelancing with AI Agents

## Overview

I have built a freelance practice around AI agents, using them to deliver services that would otherwise require a team. My clients receive consistent output, and I handle payments through Stripe while tracking work in a simple Google Sheet.

## Building the Agent

**Step 1 – Define the service**  
I decide to offer SEO‑friendly blog posts of 800 words each.

**Step 2 – Create a prompt template**  
I write a plain‑text file that specifies the target keyword, desired tone, and word count.
