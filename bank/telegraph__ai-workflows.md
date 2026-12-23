# AI workflows

# How I Stopped Drowning in My Own Workflows by Making AI Do the Boring Parts

I run a small content consultancy with three other people and, until last year, I was the bottleneck for everything. Every client brief, every draft, every invoice query, every status update — it all funneled through me. I worked long hours not because the work was hard but because the coordination was endless. The AI didn't fix that by being clever. It fixed it by being boring, consistently, at scale.

Here's what I actually built, what it cost, and where it fell over.

## The Problem Was Handoffs, Not Headlines

Most people talk about AI in terms of generating content. That's the shiny bit. The real drag in my business was the seams between tasks: turning a call transcript into a brief, turning a brief into a task list, turning a task list into a status update, turning a finished draft into a client email with the right tone. None of those steps required genius. All of them required me.

I mapped every recurring handoff on a single sheet of paper. It came to fourteen. I picked the three that ate the most time: transcript-to-brief, brief-to-task-list, and draft-to-client-email. I decided to automate those first and leave the rest alone.

## Tool Stack, Honestly Described

I use a simple setup. An AI model for text processing (I rotate between a couple of providers depending on cost per thousand tokens). Zapier for the glue. Notion as the central workspace. Loom for the occasional human touchpoint. Total monthly cost: roughly £45 for the AI API calls, £20 for Zapier, £12 for Notion. That's it.

I considered more sophisticated agent frameworks. I decided against them. Every time I looked at an agent that could supposedly reason through multi-step workflows, it either hallucinated a step or ran for forty minutes and produced something I'd have to rewrite anyway. The simple pipeline won.

## Workflow One: Transcript to Brief

A client call happens. I drop the recording into a folder. A transcription service turns it into text. That text gets fed to the AI with a prompt I spent two weeks refining. The prompt doesn't say "summarize this." It says: extract the three stated objectives, list any constraints mentioned, identify the decision-maker, flag anything the client sounded uncertain about, and output in a specific template format.

The output lands in a Notion database as a draft brief. I spend five minutes reviewing it, adjusting two or three lines, and it's done. Previously this took thirty to forty minutes per call. I do roughly eight calls a week. That's about four hours returned.

## Workflow Two: Brief to Task List

The approved brief triggers a second automation. The AI reads the brief and produces a task list with estimated hours, suggested owner (me, my junior writer, or the designer), and a rough sequence. Again, template format. Again, I review for five minutes.

The honest truth: the AI is bad at estimating hours. It consistently underestimates. I added a multiplier of 1.4 to its time estimates based on six months of data. Now they're roughly right.

## Workflow Three: Draft to Client Email

This one saved me the most sanity. When a draft is marked "ready for client" in Notion, the AI drafts a client-facing email. The prompt includes the client's communication style (I maintain short notes on each client: "formal, likes bullet points" or "casual, responds to voice notes"). It references the specific deliverable, mentions next steps, and includes a soft question to prompt response.

I still read every email before sending. But instead of writing from scratch, I'm editing. That distinction matters. Editing is faster and less draining than composing.

## The Honest Limitation

Here's where it falls over. The AI is excellent at structure and terrible at judgment. It will produce a beautifully formatted brief that completely misses the fact that the client mentioned, in passing, that their budget had been cut. It doesn't listen between the lines. It doesn't notice hesitation in a transcript. It doesn't catch the moment where a client says "that sounds fine" but means "I have concerns."

I still listen to the full recording of every call where the deal is worth more than £5,000. I still do the final read of every client email. I still make the judgment calls on tone, on when to push back, on when a client needs a phone call instead of an email.

The AI didn't replace my judgment. It cleared the runway so I could use it where it matters.

## What I'd Tell Someone Starting

Start with one workflow. Not three. One. Pick the handoff that annoys you most. Map it on paper. Write a prompt that specifies exact output format. Test it twenty times before automating anything. Expect to rewrite the prompt at least five times. Don't buy expensive tools until the cheap ones fail you.

And keep a log of every time the AI gets it wrong. That log will teach you more than any tutorial. Mine is thirty-seven entries long and growing. The patterns in it are where the real learning lives.
