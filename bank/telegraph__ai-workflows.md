# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most added friction. The workflow I use now is boring: three tools, one notation system, and a weekly review that takes 20 minutes.

## The Stack

**Obsidian** for capture and linking. **Raycast** for instant access. **Claude** (via API, not chat) for the heavy lifting. That's it. No Notion databases, no Zapier zaps, no custom GPTs.

The breakthrough wasn't adding tools. It was removing the decision points between having a thought and having that thought processed.

## Capture: Zero Friction

Raycast hotkey → "Quick Note" → type → Enter. The note lands in my Obsidian inbox with a timestamp and a `#inbox` tag. No categories, no projects, no "where does this go?" paralysis.

I average 47 capture events per week. Meeting fragments, article ideas, code snippets, half-formed arguments with myself. All raw. All searchable.

## Process: The Friday Batch

Every Friday at 4 PM, I open the inbox. Each note gets one of four fates:

1. **Delete** — 60% of captures. The thought served its purpose by being externalized.
2. **File** — 25%. Reference material goes to `References/` with a descriptive filename and two to three `[[wikilinks]]` to related notes.
3. **Task** — 10%. Actionable items get rewritten as `- [ ]` checkboxes in `Tasks.md` with a `due::` date and `context::` tag (`@computer`, `@phone`, `@errands`).
4. **Develop** — 5%. Ideas worth expanding get a `[[develop: title]]` link and move to `Projects/`.

The whole sort takes 18 minutes. I timed it.

## Develop: Where AI Earns Its Keep

For the 5% that need development, I run a local script that pipes the note content to Claude via API with a system prompt I refined over 40 iterations:

```
You are my thinking partner. Expand this seed into a structured outline with:
- Core thesis (one sentence)
- Three supporting arguments with evidence gaps marked [NEED SOURCE]
- Two counterarguments I should address
- Next concrete step (not "research more" — a specific query or action)
Output in markdown. No fluff.
```

Cost: ~$0.03 per note. Output quality: consistently useful. The `[NEED SOURCE]` markers are the key — they force me to distinguish between what I know and what I'm assuming.

I review the output, delete the hallucinations (usually 1-2 per response), and the note graduates to a project file with a real structure.

## The Weekly Review That Isn't Theater

Sunday evening, 20 minutes:

1. Scan `Tasks.md` — move completed to `Done.md`, reschedule or delete stale items
2. Open each active project — add one `[[next action]]` link if missing
3. Check `References/` for orphan notes (no incoming links) — either link or delete
4. Run a Dataview query showing notes modified this week with zero links — usually 3-4 items needing integration

The Dataview query:

```dataview
LIST FROM ""
WHERE file.mtime >= date(today) - dur(7 days)
AND length(file.inlinks) = 0
AND !contains(file.tags, "inbox")
```

## The Numbers

- **Capture to actionable**: 3.2 days average (down from 11 days with my old GTD system)
- **Projects actually shipped**: 73% completion rate (was 34%)
- **Time spent managing the system**: 38 minutes/week
- **API costs**: $4.20/month

## The Honest Limitation

This workflow fails when I'm traveling or sick. The Friday batch requires a contiguous 30-minute block and a laptop. On my phone, Raycast capture works but the review and development steps don't — Obsidian mobile is fine for reading, painful for Dataview queries and multi-pane editing.

I've tried mobile-friendly alternatives. They all add enough friction that I stop using them. So I accept the gap: two weeks a year, the system degrades to a simple capture bucket. I rebuild context when I'm back at my desk.

The alternative — a system that works everywhere but works poorly everywhere — cost me more in mental overhead than the occasional rebuild.

---

**If you try this**: Start with just the capture hotkey and the Friday sort. Run that for three weeks before adding the API step. The notation system (tags, links, Dataview) only pays off once you have 200+ notes. Before that, it's premature optimization.
