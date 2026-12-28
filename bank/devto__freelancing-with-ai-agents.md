# Freelancing with AI agents

# I Replaced 60% of My Freelance Workflow with AI Agents and Almost Went Broke Doing It

Here's what actually happened: I built a pipeline of autonomous agents that handle client research, draft deliverables, generate proposals, and monitor inboxes. It cut my admin time by roughly 14 hours per week. But in the first three weeks, I nearly missed two deadlines, sent a proposal with hallucinated pricing, and produced a content batch that read like a Wikipedia summary run through a blender.

The tooling works. The judgment still belongs to you.

## The Stack I Actually Use

I'm not running some bespoke enterprise setup. This is a solo freelancer operation with a monthly tool budget of around $180.

**Orchestration layer:** I use a custom Python script that chains calls through the Anthropic API (Claude). I tried n8n for a month but the abstraction overhead was more frustrating than helpful for non-standard workflows. The script lives in a GitHub repo, runs on a $12/month DigitalOcean droplet, and triggers via cron or webhook.

**Research agent:** Feeds on client URLs, past invoices, and industry-specific queries. It scrapes with a headless browser (Playwright), summarises findings into structured JSON, and writes to a Notion database I use as a knowledge base per client.

**Drafting agent:** Takes the research output plus a style guide I maintain per client (tone, banned phrases, formatting rules, example paragraphs). Produces first drafts of blog posts, email sequences, or documentation depending on the project type.

**Proposal agent:** Given a brief and my rate card, it generates a structured proposal document. I have it output Markdown, which I convert to a branded PDF via Pandas + WeasyPrint template.

**Inbox monitor:** Polls Gmail via API, classifies incoming messages into categories (new lead, revision request, payment, spam, urgent), and flags anything matching revision or urgent patterns for immediate human review.

Total lines of custom code: about 2,400. Not trivial, but nothing I couldn't maintain while still doing client work.

## Where It Genuinely Saves Time

**Client research before kickoffs.** I used to spend 2-3 hours per new client reading their existing content, analysing their competitors, and building a context document. The research agent now does this in about 20 minutes, producing a structured brief I review and annotate in 15 more. Net savings: roughly 2 hours per client onboarding.

**First drafts.** The drafting agent produces usable first drafts about 70% of the time. By "usable" I mean I'd estimate 30-40% editing needed rather than 100% rewriting. For long-form content (1,500+ words), I'm going from a 4-hour turnaround to about 90 minutes. That's real money when I bill hourly.

**Proposal generation.** Proposals used to be the task I procrastinated on most because they required careful thought and writing. The agent handles structure and boilerplate. I still write the "approach" and "timeline" sections myself because those require actual project judgment, but the rest is done.

## Where It Almost Destroyed My Reputation

Three incidents that changed how I operate:

**The hallucinated pricing.** My proposal agent pulled pricing data from a cached research file that was six weeks old. My rates had changed. The proposal went out with numbers from my old rate card. I caught it during review, but only because I read every proposal before sending. If I had been in a rush and auto-sent, a client would have seen outdated pricing and wondered if I was organised or just careless.

**The Wikipedia-brunch content.** The drafting agent, when given a thin brief, defaults to encyclopaedic tone. It produces accurate but lifeless copy that reads like it was written by someone who has read about a topic but never experienced it. A client in the health space almost received a blog post that was technically correct but had zero personality. Their brand voice document needed to be much more aggressive and specific to pull the agent away from that default.

**The missed revision request.** My inbox classifier misrouted a revision request as "payment confirmation" because the email contained both a payment receipt and a revision note. The client waited four days for a response. That one cost me a retainer renewal.

## What I Changed After Those Failures

I now operate under a strict rule: **no AI output reaches a client without human review, period.** No exceptions, no "it's just a quick email." The agents produce drafts. I produce final work.

I also added a verification step to the research agent. It now cross-references any pricing, dates, or specific claims against a "source of truth" document I maintain per client. If something can't be verified, it gets flagged with a `[NEEDS CHECK]` tag rather than stated as fact.

The inbox monitor now errs on the side of false positives. Anything that scores above 60% confidence on any category gets flagged for manual review. The noise level is higher, but I'd rather check 15 emails than miss 1.

## The Honest Trade-off

The system takes time to maintain. I spend roughly 3-4 hours per month updating prompts, fixing API calls that break when providers change their models, and refining the style guides that make the drafting agent useful. If I stopped maintaining it for a month, output quality would degrade noticeably.

There's also a skill atrophy risk. I've noticed that when I lean too hard on the drafting agent, my own first-draft writing gets slower and rougher. I've started writing one piece per week manually to keep my voice sharp. It feels like a gym habit more than a work habit now, but I think it's necessary.

## What I'd Tell Someone Starting Out

Don't build the whole pipeline at once. Pick one task that eats 3+ hours per week and feels mechanical. Build an agent for that single task. Run it in parallel with your manual process for two weeks. Compare outputs. Tune. Then move to the next task.

Keep your style guides in plain text files, version-controlled. They're the single highest-leverage artefact in the system. The better they are, the less editing you do downstream.

And never — ever — skip the review step because you're tired or behind schedule. That's exactly when you'll send something embarrassing. The agents are force multipliers, not replacements. They amplify whatever you feed them, including your mistakes.

The 14 hours I get back per week are real. The freedom to take on more clients or spend time on the strategic parts of my work is real. But those hours only stay valuable because I'm still the one making every final call.
