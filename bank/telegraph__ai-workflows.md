# AI workflows

# How I Actually Use AI Workflows to Get Real Work Done

I spent the first three months of using AI tools treating them like search engines with better grammar. Ask a question, get an answer, move on. The results were fine. Nothing changed in how I worked. Then I stopped using AI for answers and started using it for workflows — chained steps where the output of one prompt becomes the input of the next. That shift took my effective output from maybe 10% faster to roughly double, and it did not require learning to code or buying anything beyond subscriptions I already had.

Here is the exact stack and the three workflows I run every week.

## The Stack

- **Claude** (Pro tier) for writing, editing, and analysis
- **ChatGPT** (Plus tier) for quick drafts and brainstorming
- **Notion** for storing prompt templates and final outputs
- **Zapier** (free tier, 100 tasks/month) for connecting steps
- **Google Sheets** as the glue between tools

Total monthly cost: roughly $45. I cancelled a $29/month content tool and a $15/month transcription service after building these workflows, so it netted out close to zero.

## Workflow 1: Turning Raw Notes Into Client-Ready Summaries

I take messy meeting notes — half sentences, bullet fragments, stray thoughts. Previously I spent 45 minutes cleaning them into something sendable. Now it takes about 6 minutes.

**Step 1:** Paste raw notes into Claude with this prompt:

> "Below are my raw notes from a client meeting. Restructure them into: (1) Decisions Made, (2) Open Questions, (3) Action Items with owner and deadline placeholder, (4) Risks or concerns raised. Keep my exact wording where it matters. Flag anything ambiguous with [UNCLEAR]."

**Step 2:** Review the output. Fill in the [UNCLEAR] flags. This is the only step where I apply judgment.

**Step 3:** Paste the cleaned summary into a Google Sheet template that auto-formats it for email. Zapier sends the formatted version to my inbox as a draft.

The key insight: Claude is bad at guessing what I meant, but excellent at restructuring what I already wrote. The prompt forces it into that role.

## Workflow 2: Content Research to First Draft Pipeline

I write long-form articles and the research phase used to eat two hours per piece. Now I compress it to about 35 minutes.

**Step 1:** I feed Claude 3-5 source articles (pasted as text, not links) and ask:

> "Extract the 8 strongest factual claims across these sources. For each, note which source it came from and whether any source contradicts it. Do not summarize. Extract claims only."

**Step 2:** I review the claims, delete any that feel thin, and rearrange them into an outline in Notion.

**Step 3:** I feed the outline back into Claude:

> "Write a first draft based on this outline. Use only the claims provided. Do not add statistics or facts not in the source material. Tone: direct, practitioner, no filler."

**Step 4:** I edit the draft. This usually takes 20 minutes and involves cutting, not adding.

The honest limitation: Step 4 always takes longer than I expect. AI drafts have a specific flavor — sentences that sound complete but say nothing. I spend most of my editing time deleting those. The workflow saves me time overall, but I have learned to never skip the editing step. Publishing raw AI output has cost me credibility twice.

## Workflow 3: The Weekly Review Automation

Every Friday I used to spend an hour reviewing the week's tasks, expenses, and communications. Now a Zapier chain does most of it.

**Step 1:** Zapier pulls completed tasks from my task manager into a Google Sheet.

**Step 2:** Another Zap pulls expenses from my bank's CSV export (manual download, but automated processing).

**Step 3:** A third Zap collects starred emails from the week.

**Step 4:** All three feed into a single Claude prompt via a Zapier "Code" step (JavaScript, about 12 lines):

> "Here is this week's completed tasks, expenses, and important emails. Write: (1) A 3-sentence week summary, (2) Top 3 priorities that carried over unfinished, (3) Any expense over $50 that seems unusual. Format as plain text."

**Step 5:** The output lands in my inbox as a draft email to myself. I read it in 3 minutes, adjust priorities, and plan Monday.

## What I Got Wrong Initially

I tried to automate creative judgment. My first instinct was to build workflows that produced final outputs — finished articles, sent emails, published posts. That failed every time. AI is unreliable at the last 10% of quality that separates good from mediocre. The workflows that stuck all end with a human review step. The ones that tried to skip it got abandoned within a week.

## The Trade-Off Nobody Mentions

Prompt engineering is real work. Each workflow took me 4-6 hours to build and refine. The prompts I use today are version 8 or 9 of the originals. I spent a full weekend iterating the meeting-notes workflow before it stopped producing garbage. If you are not willing to treat prompts like small software projects — tested, versioned, refined — the workflows will frustrate you.

Also, these tools change. A prompt that works perfectly in Claude today might produce different output after a model update. I re-test my three core workflows monthly and usually tweak one or two prompts. Budget 30 minutes per month for maintenance.

## Where I Would Start If I Were Beginning Again

Pick one repetitive task that takes 20-40 minutes and involves restructuring information you already have. Build one workflow around it. Test it for two weeks before adding a second. Most people try to automate everything at once, get overwhelmed, and conclude AI does not work for them. It does. It just requires the same discipline as any other productivity system.

The meeting-notes workflow was my starting point. If you take nothing else from this, try that one prompt on your next set of messy notes. Six minutes instead of forty-five. The math sells itself.
