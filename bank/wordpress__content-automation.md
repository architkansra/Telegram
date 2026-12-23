# Content automation

# How I Automated My Content Pipeline (And What Broke First)

I spent about three years publishing manually before I admitted that most of my time went to moving text between tabs rather than thinking. The fix was not a single tool. It was a pipeline with four stages, each one small enough to debug on its own.

## The four stages

**Capture.** Every idea lands in one place. I use a single Notion database with three fields: title, angle, source link. No tags, no priority scores. If I cannot write the angle in one sentence, the idea is not ready.

**Draft.** I pull the approved ideas into a Google Doc template with H2 placeholders already written. The template forces structure before prose. I write the body in one sitting, usually 45 to 60 minutes per piece.

**Route.** A Make.com scenario watches the Notion database for a status change to "ready." When that happens, it creates a WordPress draft via the REST API, attaches the featured image from a shared Drive folder, and pings a Slack channel I check twice a day. Total runtime: about 8 seconds per post.

**Distribute.** A second scenario takes the published post, extracts the excerpt and title, and schedules three social variants through Buffer. I write the variants myself in the same template, so the automation only handles timing and posting.

## The numbers that matter

- Manual version: roughly 2 hours per post from idea to publish.
- Automated version: 65 minutes, most of it writing.
- I publish about 12 posts a month. That is 15 hours saved, and the saved time went into editing and outreach, not more volume.
- Failure rate before adding the Slack ping: I forgot to publish three drafts in one month. After the ping: zero.

## What actually broke

The first version failed in two boring ways. The WordPress API call would silently drop the featured image when the file name had spaces, so I added a rename step in Make that strips spaces and lowercases the name. The second failure was duplicate posts: if I toggled the status twice, two drafts appeared. I fixed that by adding a "published_at" timestamp field and making the scenario skip any row that already has one.

## The honest limitation

Automation rewards consistency, which means it amplifies whatever you feed it. If your drafts are thin, the pipeline publishes thin posts faster and more reliably than you ever could by hand. The time you save does not disappear; it has to be reinvested in research, editing, or distribution, or the output quality slides. I still read every post aloud before it goes live, and that step is not automated on purpose.

## A starter version in one weekend

1. Pick one bottleneck, not the whole pipeline. For most people that is scheduling and cross-posting.
2. Use native tools first. WordPress's built-in scheduling plus Buffer covers 80 percent of the need without a single integration.
3. Add one automation only when you can describe its trigger, action, and failure mode in one sentence each.
4. Keep a "manual override" field in whatever database you use. Automation that cannot be bypassed by a human becomes a liability the first time something is wrong.

The goal is not zero-touch publishing. It is removing the parts of the job that do not require judgment, so the parts that do get more of your attention.
