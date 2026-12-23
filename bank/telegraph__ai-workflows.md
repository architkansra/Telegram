# AI workflows

# How I Actually Run My Work Through AI Workflows

I run a small consulting practice alone, and AI is not a novelty for me anymore. It is the operating system of my week. But the gap between "I use ChatGPT" and "AI runs my workflow" is enormous, and most of the gap is boring. Here is the boring version, which is the one that actually pays.

## The three workflows that matter

I have tried dozens. Three survive, because they are the ones where the model's failure modes are cheap and recoverable.

**1. First-draft inbox triage.** Every morning I paste the last 24 hours of email threads into a prompt with a fixed instruction: classify each thread into one of four buckets — reply now, reply later, delegate, archive — and draft a reply for buckets one and two in my voice. I use a system prompt that includes twelve real emails I wrote last year, so the tone is anchored to actual sentences I have typed. The model gets the classification right about 90% of the time. The drafts get it right about 60% of the time, and I rewrite them. That still saves me roughly 40 minutes a day, because rewriting a flawed draft is faster than composing from nothing.

**2. Research compression.** Before a client call I need to understand a company I have never heard of. I feed the company's about page, last three blog posts, and their job postings into a single context window and ask for: a one-paragraph description of what they actually sell, the three technical decisions they have visibly made, and the two questions I should ask in the meeting. I cap the output at 250 words. The constraint matters. Without a word cap the model produces a marketing summary. With it, the summary forces a decision about what is essential, and I read the result in two minutes instead of twenty.

**3. Meeting notes to action items.** I record calls on my phone, transcribe with a local Whisper model, then run the transcript through a prompt that extracts commitments made by either party, deadlines attached, and open questions. The transcript is messy — Whisper mishears proper nouns constantly — but the extraction step is robust to that, because it is looking for verbs like "will" and "by" rather than exact names. I review the list in three minutes. Before this workflow I reread 45-minute transcripts.

## The tools, specifically

I am not loyal to vendors. I am loyal to interfaces that do not fight me.

- A local LLM runner for anything containing client data. Nothing leaves my machine for that category. The quality is lower than the frontier models, and I accept the trade.
- A frontier model in the browser for public research and drafting. Faster, better prose, and the data is not sensitive.
- A clipboard manager that stores the last fifty copied snippets. This is unglamorous and it is the single biggest productivity gain I have had. Half of my prompts are variations of prompts I already wrote, and fishing them out of chat history is slower than it should be.
- A plain text file of prompts, version controlled in git. Each prompt has a name, a date I last edited it, and a one-line note on what it is for. I treat prompts as code because they rot.

## The honest limitation

The failure mode that still bites me is confident hallucination in the middle of a plausible paragraph. The model will write seven correct sentences and one that is subtly wrong — a wrong number, a wrong attribution, a wrong technical claim — and the wrong one reads exactly like the right ones. I have stopped trusting my own eye for this. My fix is mechanical: any factual claim that will leave my desk gets verified against a primary source, and I budget time for that verification in the original estimate. If I do not budget it, I skip it, and skipping it is how I shipped a wrong statistic to a client in my second month of using these tools. That error cost me a follow-up call and some trust I would rather have kept.

## What I do not automate

I do not let AI write final client deliverables. I do not let it make decisions about money, about scope, or about whether to take on a project. Those are mine. The tool is fast at producing language and slow at producing judgment, and I have stopped asking it for the second.

The workflow that works is small, specific, and slightly tedious. That is the whole secret. The magic is in the constraint, not the model.
