# Freelancing with AI agents

# How I Run a Freelance Practice With AI Agents (And What Still Breaks)

I charge clients $150/hour for architecture work. I deliver about 30 billable hours a week. That number used to require me sitting at a desk 55 hours a week. Now it requires roughly 35. The difference is not hustle. It is a small fleet of AI agents I have wired into my freelance workflow over the past couple of years, each one doing a narrow job I used to do by hand.

This post is the honest version of that setup. What works, what does not, and the one trade-off I keep having to explain to clients.

## The Five Agents I Actually Use

I run five agents. Not one "do everything" agent. Five small ones with tight scopes. Each is a separate prompt chain with a defined input, a defined output, and a review step I do myself.

**1. The scope clarifier.** Client sends a vague brief. I feed it to this agent with my standard intake questionnaire. It returns a structured list of missing requirements, assumptions it flagged, and three questions I should ask before quoting. Input: a paragraph of client text. Output: a markdown document. Time saved: about 40 minutes per new lead.

**2. The proposal drafter.** Once I have requirements, this agent generates a first-pass proposal using my own template. It fills in scope, deliverables, timeline, and a price anchored to my rate card. I rewrite roughly 30% of it. Time saved: about 90 minutes per proposal.

**3. The code scaffolder.** For greenfield projects I give it a data model and a framework choice. It produces a repo skeleton with routing, models, migrations, and a Dockerfile. I have used this on Laravel, Rails, and FastAPI projects. It gets about 80% right. The remaining 20% is where I earn my money.

**4. The test writer.** After I write a feature, I hand it the diff. It writes unit tests for the new code paths. Coverage jumps from my usual 60% to about 85% without me writing another line. I still review every test because it occasionally asserts the wrong behavior.

**5. The status reporter.** Friday afternoon I paste my commit log and ticket updates into this agent. It produces a client-facing weekly status email in my voice. I edit one or two sentences and send. Time saved: 30 minutes per client per week.

## What I Deliberately Do Not Automate

Three things. I do not let agents talk to clients directly. I do not let agents deploy. I do not let agents quote prices without my review. The first is a trust decision. The second is a risk decision. The third is a money decision.

The money decision matters most. Early on I let the proposal agent suggest a price and I accepted it twice. Both times it underpriced by about 20% because it did not know the client's industry. I now treat its price suggestion as a floor, not an answer.

## The Honest Limitation

Here is the trade-off I keep explaining to clients. AI agents make me faster at producing work. They do not make the work better. The architecture decisions, the edge cases I catch in review, the judgment calls about what not to build — that is still me. When a client asks "did AI write this," I say "AI drafted it, I designed it, and I take responsibility for it." That sentence has cost me two contracts and won me six. Net positive, but not universal.

The other limitation is maintenance. These agents break when the underlying models update. About once a quarter a prompt that worked cleanly starts producing garbage and I spend an afternoon fixing it. I budget roughly one day per quarter for agent maintenance. If you are not willing to do that, do not build the system. A broken agent in your workflow is worse than no agent.

## How to Start If You Want To

Do not build five agents. Build one. Pick the task you find most tedious and most repeatable. For most freelancers that is proposals or status updates. Write a prompt. Test it on ten real examples. Measure the time saved against the time spent tweaking. If the ratio is worse than 3:1 after two weeks, kill it.

If it works, add a second agent only after the first one has run cleanly for a month. The failure mode I see most often is freelancers building an elaborate multi-agent pipeline before validating that any single step saves time. Pipelines amplify errors. Get one link solid, then chain.

## Numbers That Matter

- 30 billable hours per week, 35 total hours worked. That ratio was 30/55 before agents.
- Proposal turnaround dropped from one day to about two hours.
- Test coverage went from ~60% to ~85%.
- Agent maintenance costs me roughly one day per quarter.
- Two lost contracts from the "did AI write this" conversation. Six won because the delivery speed was visible.

The work did not get easier. It got faster. Those are different things, and clients can tell the difference.
