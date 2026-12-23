# AI workflows

# The AI Workflow That Stopped Me Drowning in My Own Notes

I used to keep four systems running at once: a notes app, a task manager, a bookmark folder, and a folder of half-finished drafts. Each one was supposed to make me more organised. Together they made me lose things. I would remember writing a useful paragraph, then spend twenty minutes hunting across apps for where it lived.

The fix was not another app. It was a single workflow that treats AI as a filing clerk and editor rather than as a generator of finished work. Here is the exact system, built over roughly six months of daily use, that I now run every morning in under fifteen minutes.

## The three buckets

Everything I capture goes into one of three places. No exceptions, no "I'll sort it later."

**Inbox.** A single plain-text file called `inbox.md`. Every stray thought, link, quote, or question lands here with a timestamp I type myself, like `2024-03-12 09:14 — idea for client onboarding`. The format does not matter; the rule does: nothing stays in the inbox longer than twenty-four hours.

**Library.** A folder of markdown files, one per topic. Each file starts with a one-line summary, then bullet points of facts, then a "sources" section at the bottom. I never write prose here. Prose belongs in the third bucket.

**Workbench.** This is where drafts live. One file per active project, named by project, not by date. A draft moves from workbench to "done" only when it has been sent to a client or published.

The point of separating them: capture is cheap, storage is structured, and drafting is deliberate. Most people mix all three in one notes app and wonder why their search returns noise.

## The morning routine

I run this sequence every day before opening email. It takes about twelve minutes.

1. Open `inbox.md`. Read top to bottom.
2. For each item, decide: delete, file into a library topic, or promote to a workbench draft. Most items get deleted. That is the honest truth of capture systems — eighty percent of what feels urgent at 9pm is worthless by morning.
3. Once the inbox is empty, open the library file most relevant to today's first task. Read its summary line only. If the summary no longer matches the bullets, rewrite the summary in one sentence.
4. Open the relevant workbench draft. Write the next concrete paragraph, even if it is bad. The goal is momentum, not quality.

Step four is where I lean on AI, but narrowly.

## Where AI actually fits

I do not ask AI to write first drafts. The voice is always wrong and the structure drifts. Instead I use it for three specific jobs, each with a fixed prompt I keep in a text snippet.

**Job one: turning inbox bullets into library entries.** I paste a messy inbox line and ask: "Extract the concrete claim, the source if mentioned, and one sentence of context. Return as three lines: Claim / Source / Context. If any is missing, write UNKNOWN." This forces the model to be honest about gaps instead of filling them with plausible fiction.

**Job two: finding contradictions in the library.** Once a week I paste two or three library files and ask: "List statements across these files that disagree with each other. Quote the exact lines." I have caught three cases where I had written the opposite of an earlier conclusion. No amount of searching would have surfaced those by eye.

**Job three: editing for length.** When a draft is too long, I paste a paragraph and ask: "Cut this to half the words. Keep the numbers and the named tools. Remove hedging." Then I read the result and rewrite it myself. The AI version is never final. It is a sketch that shows me what is load-bearing in my own prose.

## The numbers that matter

After six months on this system, my inbox empties in under five minutes most days. My library has grown to around ninety topic files, each averaging forty lines. Search time for a specific fact dropped from "scroll and hope" to under thirty seconds because every file's summary line is searchable.

The workbench is the part that improved least. I still procrastinate on drafts. The system does not solve motivation; it only removes friction. That is the trade-off I accept: the workflow makes starting easier, but finishing still requires me to sit with discomfort.

## One honest limitation

The system assumes you will maintain it daily. Miss three days and the inbox becomes a graveyard, the library summaries go stale, and the whole thing collapses back into the old chaos. There is no automation that rescues a neglected system. The discipline is the product, and the AI is just the assistant.

If you adopt only one part, make it the inbox plus the twenty-four-hour rule. Everything else can grow later. A single empty inbox each morning is worth more than a perfect library that never gets updated.
