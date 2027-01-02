# AI workflows

# The Workflows That Actually Stuck in My AI Stack

I have spent the last few months building, breaking, and rebuilding AI workflows. Most of them failed. Not because the models were bad, but because I designed them like magic tricks instead of pipelines. Here is what survived.

## Start With the Boring Parts

The first mistake I made was starting with the model. I would pick GPT-4 or Claude, write a clever prompt, and then wonder why the output was inconsistent. The issue was never the model. It was the plumbing around it.

Every workflow I now run has three layers before the model ever sees a prompt.

**Layer one: input normalization.** If data comes in from a form, an email, or a webhook, it gets cleaned first. Names get trimmed. Dates get parsed into ISO format. URLs get validated. I use a simple Python function with `pydantic` models for this. Nothing fancy. The point is that the model never sees raw, messy input.

**Layer two: routing.** A small classifier decides which workflow path to take. I started with a rule-based router using regex and keyword matching. It handles about seventy percent of cases. The remaining thirty percent go to a cheap, fast model like Claude Haiku or GPT-4o-mini with a classification prompt. Total cost per routing decision: roughly two thousandths of a dollar.

**Layer three: context assembly.** Before the main model runs, I pull relevant documents, previous conversation history, and any structured data into a single context block. I cap this at four thousand tokens. More context does not mean better output. It usually means the model gets confused.

## The Workflows That Earned Their Keep

**Content review pipeline.** I write a draft, then send it through a workflow that checks grammar, flags claims that need citations, and suggests tighter phrasing. Three model calls in sequence. The first uses a small model for grammar. The second uses a larger model to identify unsupported claims. The third rewrites flagged sections. Total time: about twelve seconds per article. Cost per run: roughly four cents.

**Lead qualification.** When someone fills out a contact form, the workflow pulls their company domain, checks their website, and generates a brief summary of what the company does. Then a model scores the lead from one to five based on fit. I review everything scored three or above. This saves about two hours per week of manual research.

**Meeting notes to action items.** I drop a transcript into a folder. The workflow extracts decisions, action items with owners, and open questions. It then formats these into a structured JSON object that I import into my task manager. Accuracy is not perfect. I still read the output. But it catches about eighty-five percent of action items that I would have missed while tired.

## The Tools I Actually Use

I have tried most of what is out there. Here is what stuck.

**n8n** for orchestration. It is self-hosted, which means my data stays on my own server. The visual editor is genuinely useful for debugging. I run it on a five-dollar-per-month VPS. The learning curve is real, but once you understand nodes and expressions, it becomes fast to build.

**LangChain** for the model interactions. I know people complain about it. They are right that it can be over-engineered. But for chaining prompts, managing memory, and handling retries, it saves me from writing boilerplate. I use it sparingly. Just the parts I need.

**SQLite** for logging. Every workflow run gets logged: input, output, tokens used, cost, and whether I manually corrected the result. This is the most boring tool in my stack and the most important one. Without logs, I cannot tell whether a workflow is improving or degrading.

**Python** for everything else. I resist adding new tools. Every additional service is another thing that can break at two in the morning.

## The Honest Trade-Off

Here is what nobody tells you about AI workflows. They do not reduce work. They transform it.

Before, I spent three hours writing a report. Now I spend forty-five minutes writing prompts, cleaning data, and reviewing output. The net time saved is real, about two hours. But the nature of the work changed. I went from creating content to reviewing and correcting content. That is a different kind of mental load.

There is also a failure mode that is hard to catch. Sometimes the output looks correct but contains a subtle error. A wrong number. A misattributed quote. A recommendation based on a misread input. These slip through because the output is fluent and confident. I now spot-check at least one in five outputs manually, even for workflows I trust.

## What I Would Tell Someone Starting Out

Pick one workflow. Just one. Make it work badly. Then improve it. Do not build five workflows at once. Do not buy a course. Do not watch a tutorial about building an AI agent in ten minutes.

Start with a task you do at least three times per week. Automate the input collection. Add the model. Log everything. Review the output honestly. Fix what breaks. Repeat.

The goal is not to build something impressive. The goal is to build something you actually use.
