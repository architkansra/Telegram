# AI workflows

# How I Built an AI Content Workflow That Runs Without Me

The first time I tried to publish a series of articles automatically, I spent an entire Sunday copying text between browser tabs. By midnight my wrists ached and I had three half-finished drafts. I realized the bottleneck wasn’t the writing—it was the handoff between idea, draft, and publication. So I rebuilt the process as a repeatable workflow.

Here is the system I use, the tools I connect, and the one trade-off I accept.

## The workflow in four steps

**Step 1: Capture the idea in a spreadsheet.**  
I maintain a single Google Sheet with four columns: topic, target word count, status, and publish date. When I change a row’s status to “ready,” that row becomes the trigger for everything that follows. I never write directly in the publishing tool anymore. The sheet is my inbox.

**Step 2: Send the prompt through an automation platform.**  
I use Make.com to watch that sheet. When a new row hits “ready,” the platform pulls the topic and word count, then sends them to a language-model API with a fixed prompt. The prompt asks for a structured outline first, then a full draft, then a headline and meta description. I keep the prompt in a separate Google Doc so I can tweak the tone without touching the automation logic.

**Step 3: Review and queue in a writing tool.**  
The model’s output lands in a Notion database. I skim it for factual errors and cut any repetitive transitions. I do not rewrite from scratch. If a draft needs more than ten minutes of editing, I reject it and adjust the prompt instead. Accepted drafts move to a “scheduled” view.

**Step 4: Publish to Telegraph.**  
A second automation pulls the approved draft from Notion and posts it to Telegraph using the platform’s API. It pastes the title, body, and tags exactly as formatted. The article goes live without me opening a browser.

## Numbers I track

- **Draft generation time:** under 90 seconds per article once the row is marked ready.
- **My manual time per article:** about eight minutes, mostly review and tag selection.
- **Batch size:** I usually queue twenty rows at once. The automation processes them sequentially while I do other work.
- **Failure rate:** roughly one in fifteen drafts hits a formatting error and needs a manual re-run.

## The honest limitation

The trade-off is rigidity. Because the prompt and the sheet structure are fixed, the workflow struggles with breaking topics that require a different voice or format. If I suddenly need a personal essay or a news-style piece, I have to pause the automation and write it manually. The system earns its keep on standard, repeatable articles, but it is not a substitute for editorial judgment on every subject.

## Why this matters

Automation only saves time if the handoffs are predictable. I stopped trying to make the AI write like me and started making my process machine-readable instead. The result is a backlog of published articles that I did not type word for word, but that still passed through my review before going live.
