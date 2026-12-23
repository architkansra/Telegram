# AI workflows

# The AI Workflow I Use to Turn Rough Ideas Into Finished Work

I used to keep 73 half-finished drafts in a folder called `drafts_final_v2`. Most were good starts with no ending. The problem was not writing; it was deciding what to write, in what shape, and when to stop polishing. My current workflow fixes that by separating thinking, drafting, editing, and publishing into four distinct passes.

## 1. Idea bank with strict fields

I keep one Notion database called **Idea Bank**. Every row has five fields:

- **Topic**: one sentence, no cleverness allowed
- **Reader problem**: the specific frustration the piece should solve
- **Format**: explainer, checklist, case study, or opinion
- **Proof**: one number, example, or personal mistake I can include
- **Status**: `raw`, `briefed`, `drafted`, `edited`, `published`

I do not start writing until a row reaches `briefed`. A brief is five bullets: reader, promise, main argument, three supporting points, and one caveat. If I cannot write the brief in three minutes, the idea is not ready.

## 2. Batched prompting, not one-off chatting

When 15 to 25 rows are marked `briefed`, I export them as a CSV and run a small script that turns each row into a prompt file. The prompt template is deliberately plain:

> Write a 900-word practical article for [reader]. Problem: [problem]. Argument: [argument]. Include three concrete examples and one honest limitation. Tone: direct, no hype, no generic introductions. End with a short checklist.

I generate outlines first and reject any outline that could fit ten other topics. Only the surviving outlines become drafts. This step alone removes about 30% of ideas that looked good in my head but were too vague on paper.

## 3. Two-model drafting with a human gate

I use one model for structure and another for prose. The first produces a numbered outline with section jobs. The second writes from that outline only, with a hard instruction not to add new claims.

My editing pass is non-negotiable and takes about 12 minutes per 900 words:

1. Delete the first paragraph if it sounds like a brochure.
2. Replace every abstract phrase with a concrete object, number, or action.
3. Check each factual claim against a source or my own notes.
4. Add one mistake I actually made.
5.
