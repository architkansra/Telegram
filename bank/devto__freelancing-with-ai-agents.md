# Freelancing with AI agents

# How I Run My Freelance Business With AI Agents (And What Still Needs Me)

I charge $1,200 for a content audit that used to take me three weeks. Today the same audit takes me two days, and the margin is better than it has ever been. The difference is not that I work faster. It is that I stopped doing the work alone.

Here is exactly how I have wired AI agents into a solo freelance practice, what broke along the way, and the one part I refuse to automate.

## What I mean by "agent"

For this article I am not talking about a chatbot you paste prompts into. I mean a small system with three parts: an input trigger, a model that can decide what to do next, and a tool it can act with. A chatbot answers a question. An agent completes a job.

My simplest agent is a research bot. It takes a URL, fetches the page, pulls the top twenty search results for a keyword, and returns a structured brief: title, angle, gap, and three source links. I built it in n8n with a Claude node doing the reasoning. It is not magic. It is a pipeline with a model in the middle deciding which step comes next.

## The three agents that pay my rent

**1. The intake agent.** When a prospect fills my form, an n8n workflow triggers. It reads the company URL, checks their blog, summarizes their last five posts, and drafts a reply email proposing a scope and price. I read the draft, adjust one or two sentences, and send. This alone saved me roughly six hours a week of unpaid business development.

**2. The research agent.** For any SEO or content project, I feed it the target keyword and competitor URLs. It returns a brief with entities, questions people ask, and content gaps. I used to do this by hand in a spreadsheet. Now it is a JSON file I review in twenty minutes.

**3. The QA agent.** Before delivery, I run the finished draft through a second agent that checks brand voice consistency, factual claims against my source list, and readability. It returns a numbered list of issues. I fix the real ones and ignore the rest.

Total cost to run all three: about $40 a month in API calls. Total time saved: roughly fifteen hours a week. At my rate, that is the difference between a part-time income and a full-time one.

## The workflow I actually follow

1. Client fills the intake form.
2. Intake agent produces a draft proposal. I edit and send.
3. On approval, research agent produces the brief. I read it and mark what feels wrong.
4. I write the deliverable myself, using the brief as scaffolding.
5. QA agent reviews it. I fix what matters.
6. I send the final file plus a short Loom video explaining the choices.

Notice step four. The writing is still mine. The agents handle collection, comparison, and checking. The judgment stays with me, and that is the part clients are actually paying for.

## What broke

The first version of my research agent confidently invented statistics. I shipped one audit with a fabricated search-volume number because I skimmed instead of verified. The client caught it. I refunded half the invoice and rewrote my process so every number now has a source URL attached, and I click through at least the top three before anything leaves my desk.

I also tried a fully autonomous agent for writing first drafts. It produced fluent, empty prose. Clients could not tell it was AI, but they could tell it was not good. I stopped using it for anything a human would read.

## The honest limitation

Agents are excellent at tasks with a clear correct answer and terrible at tasks where the answer depends on taste. They can gather, compare, and check. They cannot tell a client that their real problem is positioning, not content. That conversation is the job, and it is the reason my rate has gone up rather than down.

## What I would tell you to do first

Do not build an agent. Build the manual process first, document every step, then replace one step with an agent. I wasted two weeks automating a workflow I had never actually done by hand, and the result automated the wrong thing. Start with a spreadsheet and a checklist. Automate only after you know what good looks like.

If you want a place to start, n8n has a free self-hosted tier, Claude and OpenAI both expose agent-friendly APIs, and Perplexity is the best research tool I have found for quick grounded answers. Budget one weekend to wire your first agent, then a month to learn where it lies to you.

The freelancers who will do well in the next few years are not the ones who replace themselves with agents. They are the ones who use agents to buy back the hours they spend on collection, so they can spend those hours on the thinking clients cannot get anywhere else.
