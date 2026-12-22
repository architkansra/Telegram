# AI workflows

# How I Build AI Workflows That Actually Ship Work

I stitch models into boring business tasks, and the pattern is always the same: the workflow fails not because the model is dumb, but because nobody drew a box around what "done" means. Here is the scaffolding I use.

## Start with the boring unit of work

Pick one repeatable task with a clear input and output. For me that was turning inbound support emails into tagged tickets. Input: raw email body. Output: category, urgency (1-4), and a one-line summary. Nothing creative. If the task needs judgment about brand voice or legal risk, I leave it human.

## The three-layer pipeline

1. **
