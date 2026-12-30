# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I resisted this for months. The pitch sounded like snake oil: "Automate your entire freelance business with AI agents." Then I watched a colleague bill 30 hours for work that took him four, and the breakdown showed exactly where the time went.

He wasn't using magic. He had a system.

Six months later, I run three agents that handle research, first-draft deliverables, and client communication prep. They save me roughly 16 hours a week. But they also introduced a problem I didn't expect—one I'll get to.

## The Stack That Actually Works

I use three tools in sequence. None of them are "AI agents" in the autonomous sense. They're prompt chains with memory and tool access, orchestrated through a lightweight framework.

**Agent 1: Research & Brief Synthesis**  
Built on LangChain with a Chroma vector store. I feed it the client's website, their last three blog posts, any PDFs they've shared, and the project brief. It outputs a 2-page briefing doc with: audience pain points extracted from their content, competitor positioning gaps, recommended structure, and 5-7 specific angles to test.

Cost: ~$0.40 per project in API calls. Time saved: 2-3 hours of manual research per engagement.

**Agent 2: First-Draft Generation**  
This one runs on a fine-tuned Llama-3-70B hosted on Together AI. I prime it with the briefing doc, my style guide (a 3-page markdown file with voice rules, forbidden phrases, formatting preferences), and 20 of my best past deliverables as few-shot examples.

It produces a 1,500-2,000 word draft in about 90 seconds. Quality varies. For technical B2B content, it hits 80% of where I need it. For opinion pieces or brand voice work, it's more like 40%.

Cost: ~$0.12 per draft. Time saved: 3-4 hours of blank-page syndrome.

**Agent 3: Client Prep & Follow-Up**  
A simple GPT-4o chain with access to my Notion CRM via API. Before every call, it pulls the client history, last deliverable feedback, outstanding action items, and generates a one-pager: "Here's where we left off, here's what they've asked for since, here are three questions to move the project forward."

After the call, I dictate raw notes (2-3 minutes). It structures them, updates the CRM, and drafts the follow-up email.

Cost: ~$0.08 per interaction. Time saved: 30-45 minutes per client touchpoint.

## The Orchestration Layer

I don't use a fancy agent framework. I use a 200-line Python script that runs on a cron job and exposes a CLI. Type `freelance research "Acme Corp" "blog series"` and it spins up Agent 1, saves output to `/projects/acme-corp/brief.md`, then prompts me to approve before triggering Agent 2.

The script handles:
- API key rotation across providers
- Token budget enforcement (hard cap at $2/project)
- Version control for every agent output (git commits with structured messages)
- A simple approval gate: nothing leaves my machine without me hitting `y`

Total build time: two weekends. Maintenance: ~30 minutes a month updating prompts when model behavior drifts.

## Where It Breaks

**The trade-off: I've lost some of my edge on discovery.**

When I did research manually, I'd stumble into rabbit holes—a Reddit thread revealing how customers actually talk about the problem, a competitor's buried case study with a metric I could steal, a comment on a YouTube video that reframed the whole angle. The agent finds what I ask it to find. It doesn't wander.

Three projects in the last quarter, I caught this too late. The drafts were competent but generic. Clients didn't complain, but they didn't renew either. I now build in a mandatory 45-minute "manual dig" session after Agent 1 finishes. I click through sources, search adjacent terms, talk to one real user if possible. The agents handle the scaffold. I still have to lay the bricks.

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg. project hours | 28 | 19 |
| Research time | 3.2 hrs | 0.8 hrs + 0.75 hrs manual dig |
| First draft time | 4.5 hrs | 0.5 hrs (review/edit) |
| Client prep time | 0.75 hrs/call | 0.15 hrs/call |
| Hourly effective rate | $142 | $209 |
| Client renewal rate | 68% | 71% |

The renewal rate uptick isn't from the agents. It's from having more bandwidth to actually think about strategy instead of drowning in execution.

## What I'd Tell My Past Self

Start with one agent. Not three. Pick the task you do most often that feels like drudgery but requires context. For me, that was research. Build it ugly. Use a Jupyter notebook. Hardcode everything. Only add orchestration when the notebook becomes embarrassing.

And protect the manual dig. That's where the work becomes yours.
