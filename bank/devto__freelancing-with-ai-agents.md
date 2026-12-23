# Freelancing with AI agents

# Freelancing with AI Agents: How I Cut Delivery Time in Half Without Losing Clients

I have been freelancing full-time for six years, mostly building small SaaS features and internal tools for clients who found me through referrals. About a year ago I started letting AI agents do the boring parts of my job. Not the thinking parts. The boring parts. My average delivery time for a typical feature dropped from roughly ten days to about four, my revision rate stayed flat, and I did not lower my prices. This post is the honest version of how that actually works, including the part where it backfired on me.

## What I Actually Delegate

I use three agents in my workflow, and I am specific about what each one touches.

The first is a code-generation agent running inside my editor. I feed it a written spec and a small amount of example code from the client's existing repository. It produces the scaffolding: routes, models, serializers, basic CRUD. I never let it invent architecture. It fills in the skeleton I sketched in a ten-minute planning session.

The second is a test-writing agent. After I write a function, I paste the function and ask for edge-case tests. It is genuinely better than me at thinking of null inputs, unicode edge cases, and off-by-one boundary values. I review every test and delete the ones that test implementation details rather than behavior.

The third is a documentation agent. I give it the final diff and ask for a changelog entry plus an internal README update. This is the one I trust the least and the one that saves me the most time, because clients love readable changelogs and I hate writing them.

## The Workflow That Survived Contact With Reality

My process for a typical feature now looks like this.

1. Ninety-minute call with the client. I take notes by hand. No recording, no transcription agent. I want to own the requirements.
2. I write a one-page spec in a shared doc. Acceptance criteria, out of scope, data model. This is the single most important artifact. If the spec is vague, the agent output is garbage.
3. I sketch the folder structure and key interfaces by hand. Twenty minutes.
4. I hand the spec plus the skeleton to the code agent. It generates the boilerplate. I review every file in a separate pass, not inline, so I do not rubber-stamp its output.
5. I write the core business logic myself. Agents are bad at domain rules that exist only in a client's head.
6. Test agent writes the test suite. I prune it.
7. Documentation agent writes the changelog. I rewrite anything that sounds like marketing.
8. I run the full suite, deploy to a staging URL, and record a two-minute Loom walkthrough. That video is what I bill against.

The agent steps take about two hours total. The human steps take about fourteen. Before agents, the same feature took roughly twenty-two hours spread over ten days.

## What Changed About Pricing

This is the part people get wrong. When you get faster, the temptation is to either drop your rate or bill fewer hours. I did neither. I switched to fixed-price quoting on features where the scope is well-defined, and I kept my hourly rate for anything exploratory or ambiguous.

The agent does not make me more valuable per hour. It makes me more valuable per feature, because I ship more of them per month. I raised my fixed prices slightly because my turnaround is faster and my testing coverage is better. Two clients asked why. I showed them the test report and the Loom. Nobody pushed back.

One warning: if you bill hourly and start using agents heavily, you are effectively taking a pay cut for the same output. Track your own hours honestly for a month before deciding whether to switch billing models. I did, and the numbers were uncomfortable.

## Where It Broke

I lost a week on a project where I let the code agent design a data migration. It produced something that looked correct, ran locally, and failed silently in production because it misunderstood the ordering of a foreign key constraint. I had reviewed the diff. I had run the tests. The tests passed because the agent had also written tests that happened to mirror its own wrong assumptions.

That is the failure mode. Agents are consistent in their errors. When they are wrong, they are wrong in a way that looks plausible, and they will write tests that confirm the plausibility.

Since then I have one rule: any agent-generated code that touches production data, authentication, or billing gets a manual rewrite of the critical path by me, with a second human review if the client's budget allows. Agents are great at the middle of the pyramid. They are dangerous at the edges.

## The Honest Trade-Off

The limitation is not accuracy. It is attention. When an agent produces eight files in four minutes, my review instinct gets lazy. I have caught myself approving diffs I did not fully read. The fix is boring: I cap agent output at roughly two hundred lines per review pass, and I review in a separate sitting from when I generated it. If I cannot explain every line to the client, it does not ship.

The second cost is that my skills atrophied in specific ways. I am slower at writing boilerplate by hand than I was two years ago. I am fine with that for now, but it means I cannot walk into a client codebase with no agent access and perform at my old speed. I keep a weekly practice of writing a small feature by hand, with no agent, just to stay sharp. It is humbling and worth doing.

## If You Want to Start

Pick one repetitive task. Not
