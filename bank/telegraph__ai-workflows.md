# AI workflows

# How I Run Five AI Workflows That Actually Save Me Time Each Week

I used to treat AI like a search engine with extra steps. Type a question, get an answer, move on. It took me months to realize the real gain comes from chaining small tasks into repeatable workflows rather than asking one-off questions. Once I made that shift, I stopped spending my evenings on admin work I never enjoyed.

Here are five workflows I run every week. Each one took roughly an afternoon to build and now runs in under ten minutes.

## 1. Inbox triage to task list

Every morning I export my inbox to a text file and feed it to a local model with a single instruction: classify each message as "reply needed," "delegate," "archive," or "waiting on others," and extract any deadline mentioned. The output lands in a markdown table. I paste it into my task manager and I'm done.

The trick is the prompt. I give it three example classifications from my own email so it learns my taste. Without those examples, it flags half my newsletters as "reply needed."

Time spent per run: four minutes. Time saved: about thirty minutes of manual sorting.

## 2. Meeting notes into action items

I record meetings with a transcription tool and drop the transcript into a workflow that does two things. First, it pulls out decisions made. Second, it lists action items with owners and deadlines. I then review and correct before sending.

The correction step matters. The model once assigned a budget approval to me that I had explicitly declined in the meeting. Now I treat the output as a draft, not a record.

Time spent per run: ten minutes of review. Time saved: roughly an hour of note-writing and follow-up emails.

## 3. First draft of recurring reports

I have three weekly reports that follow the same structure. I keep a template and a folder of raw numbers. The workflow fills in the template, writes the narrative summary, and flags any number that deviates more than fifteen percent from the prior week.

The flagging rule is the useful part. It forces me to look at what changed instead of skimming identical paragraphs. I still verify every figure by hand before sending.

Time spent per run: fifteen minutes. Time saved: about ninety minutes.

## 4. Research synthesis

When I need to understand a new topic, I collect five to ten source documents, drop them into a context window, and ask for a structured summary with three sections: key claims, points of disagreement between sources, and gaps where no source gives evidence. The third section is where the value lives. It tells me what to investigate next instead of letting me think I'm finished.

Time spent per run: twenty minutes of reading the summary plus follow-up questions. Time saved: hard to measure, but I'd guess two to three hours of unfocused reading.

## 5. Code review pre-check

Before I submit a pull request, I run the diff through a model with a checklist prompt: are there obvious bugs, missing error handling, or style violations against our guide? It catches the boring stuff I miss when I'm tired. It does not catch architecture problems, and I learned that the hard way after a refactor that passed every check but broke a downstream service.

Time spent per run: five minutes. Time saved: fewer review cycles with teammates, maybe an hour per PR.

## The honest limitation

Every workflow above requires me to stay in the loop. The moment I treated any output as final, the quality dropped and, in one case, a wrong number reached a client. These tools are fast drafters. They are not decision-makers. The time I save comes from not writing first drafts, not from skipping review.

If you build your own set, start with one workflow you run weekly, measure the time honestly for two weeks, and only add a second once the first one feels boring. That discipline kept me from building automations I'd abandon.
