# AI workflows

# How I Built an AI Workflow That Actually Survives Contact With Reality

I've been running AI-assisted processes for content drafting, data cleanup, and customer email triage for the better part of two years. Most of the workflows I tried in the first few months collapsed within weeks. The ones that stuck share a few structural properties that are worth spelling out, because nobody talks about the plumbing — only the demos.

## The Core Principle: Treat AI as a Transform, Not a Decision-Maker

Every durable workflow I've built follows the same architecture: **human decides, AI transforms, human verifies.** The model never initiates a process, never chooses between strategic options, and never sends anything directly to a client. It sits in the middle of a pipeline as a converter — turning messy input into cleaner output that a person then checks.

This sounds obvious written down. In practice, the temptation to let AI "just handle it" is constant, especially when the output looks confident. I learned this the hard way when an AI-generated client summary dropped a critical contract clause. The sentence was grammatically perfect and completely wrong in meaning. Since then, I enforce a two-pass rule: the AI produces a draft, and I run a separate verification prompt that asks the model to flag any claims it cannot trace back to the source material. That second pass catches roughly 80% of hallucinated details before I even read the output.

## The Stack I Actually Use

Here is the concrete tooling for my three main workflows:

**Content drafting.** I start in a plain text file with a structured outline — headings, key points, target word count, audience notes. I paste that outline into Claude or ChatGPT with a detailed system prompt that specifies tone, reading level, and banned phrases. The model produces a first draft. I then paste that draft into a grammar and style checker (LanguageTool catches issues that Grammarly misses, particularly in technical writing). After editing, I run the final text through an AI detector not because I'm worried about getting caught, but because if the detector flags a section as "likely AI," I rewrite that section by hand. It forces me to add genuine insight rather than smooth filler.

**Data cleanup.** I use Python scripts with pandas to normalize CSV exports from clients. When the data is messy enough that regex fails — inconsistent address formats, half-structured free-text notes — I pipe the problematic column into an API call to GPT-4 via the OpenAI Python library. The prompt instructs the model to return structured JSON with specific fields. I parse the JSON, validate it against expected schemas, and flag any rows where the model returned `null` or unexpected values for manual review. In a batch of 2,000 records, this approach typically flags 50 to 120 rows for human eyes — about 3-6% of the dataset.

**Email triage.** I built a simple classifier using a fine-tuned model hosted on Replicate. Incoming support emails get classified into one of eight categories (billing, technical issue, feature request, cancellation, etc.) with a confidence score. Anything above 0.92 confidence gets a suggested response template pulled from a library. Anything below that threshold goes to a human queue with the model's classification as a hint, never as a decision. The false-positive rate at the 0.92 threshold is about 1 in 400, which is acceptable because the suggested template still requires my approval before sending.

## Where the Workflows Break

No system is seamless. My biggest ongoing limitation is **context drift in long documents.** When I ask an AI model to rewrite or summarize a document longer than about 4,000 tokens, the quality of the output degrades noticeably in the second half. The model starts echoing earlier phrasing, losing track of arguments made in the first section, or conflating two distinct points. I handle this by chunking documents into sections of roughly 1,500 tokens, processing each chunk independently, and then running a final integration pass where I manually stitch the chunks together and check for coherence. It adds about 15 minutes to a document that would otherwise take 45, but it produces output I can actually stand behind.

The second weakness is **domain-specific jargon.** Generic prompts produce generic results. If I'm writing about HIPAA compliance or agricultural insurance, I have to build a glossary of correct terms and paste it into the system prompt with each request. Without that scaffolding, the model invents plausible-sounding but wrong terminology about 30% of the time in specialized fields.

## What I Stopped Doing Early

I stopped trying to build fully autonomous pipelines. I stopped using AI to make judgments about people — lead scoring, personality assessments, anything that touches a human decision about another human. I stopped treating the first output as good enough and started treating it as raw material. And I stopped assuming that because a workflow works once, it will work on the hundredth input without variation. Every batch needs spot-checking. Every model update needs re-testing against your specific prompts.

The workflows that survive are the boring ones. They don't impress anyone in a demo. They just produce consistent, checkable output that saves me four to six hours a week across all three processes — which, over a year, is real money and real breathing room.
