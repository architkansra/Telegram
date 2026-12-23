# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing My Mind)

I used to think AI coding tools were either magic or garbage, depending on which demo I watched last. After about eighteen months of using them on real client work, my answer is more boring: they're a very good junior engineer who never sleeps, has no ego, and occasionally invents APIs that don't exist.

This post is the workflow that survived. Not the one I tried for a week and abandoned. The one I still use.

## The Problem I Was Trying to Solve

I'm a solo consultant. I ship full-stack features for clients who pay by the milestone, not by the hour. My bottleneck was never typing speed. It was context switching: jumping between a React component, a Prisma migration, a Stripe webhook handler, and a Slack thread asking "is this done yet?"

AI didn't make me type faster. It made me stay in the problem longer without breaking flow.

## My Actual Workflow

I use three tools, each with a strict job. Mixing their jobs is where people waste hours.

### 1. Copilot for the mechanical stuff

GitHub Copilot lives in my editor and handles the code I already know how to write but don't want to type. Boilerplate, test scaffolding, CRUD endpoints, repetitive JSX. The rule I follow: if I can describe the next ten lines in one sentence, Copilot writes them.

Concrete example: I was building an admin table with sortable columns, pagination, and row selection. I wrote the header component, then typed a comment `// sortable column header with asc/desc indicator` and accepted the suggestion. Copilot generated 40 lines. I changed three variable names and moved on. Total time saved: maybe twelve minutes. That's not glamorous, but twelve minutes times thirty features is a real afternoon.

The trick is accepting partial suggestions. I never hit "accept all" on a full function. I accept one block, read it, then decide on the next. This sounds slow, but it keeps me from committing code I don't understand.

### 2. A chat model for design, not code

When I'm stuck on architecture, I stop coding and open a chat window. I paste the relevant files, state the constraint in plain English, and ask for three options with trade-offs.

Last month I had a billing feature where a payment could be retried three times and I needed idempotency keys that survived server restarts. I described the data model and asked for approaches. The model suggested a Redis lock, a database unique constraint, and an in-memory map. I rejected the in-memory map immediately (obvious), asked it to compare the other two under failure scenarios, and picked the database constraint. The whole decision took twenty minutes. Without it, I would have spent an hour reading docs and then picked the first thing that compiled.

I do not paste chat output into my codebase. I treat it as a rubber duck that reads faster than I do.

### 3. A dedicated agent for refactors and migrations

For large mechanical changes, I use an agent-style tool that can edit multiple files. Renaming a domain concept across forty files, upgrading a framework version, migrating from one ORM to another. These are tasks with a clear before and after, which is exactly where agents shine.

My rule: the task must have a verification step I can run automatically. If I can't write a test or a build command that proves it worked, I don't delegate it. "Make the code cleaner" is not a task. "Rename `user` to `account` everywhere and keep tests green" is.

## Where It Falls Apart

Here's the honest part. AI is terrible at three things in my experience.

First, anything with hidden state. If a bug depends on the order events fire, or a race condition in a queue, the model will confidently write a fix that doesn't reproduce the problem. I've wasted hours chasing AI-generated patches for bugs that were in the test setup, not the code.

Second, unfamiliar libraries. Give Copilot a library it hasn't seen much of, and it will hallucinate methods. I once spent forty minutes debugging a "method does not exist" error before realizing the suggestion was for a different version of the package. Now I verify every unfamiliar API call against the docs before accepting.

Third, security-sensitive code. I never let AI write auth logic, payment validation, or anything touching secrets. I'll use it to explain a standard, but the implementation is mine. The risk of a subtle bug in auth code is not worth the time saved.

## What I Stopped Doing

I stopped using AI for code I don't understand. Early on I accepted suggestions for a WebSocket reconnection strategy because it looked right. Three weeks later I was debugging ghost connections at 2am. I rewrote it myself in an afternoon. The AI version was subtly wrong about backoff timing, and I had shipped it without reading it carefully.

Now my rule is simple: if I can't explain the suggestion to a colleague, I don't merge it. This single habit probably saved me more time than all the tools combined.

## A Simple Starting Plan

If you're starting from zero, don't install everything at once. Do this:

1. Turn on inline completion in your editor for one week. Use it only for boilerplate and tests. Track how many suggestions you actually keep. If it's under thirty percent, your codebase might be too unusual for good completions, or your prompts are too vague.

2. Pick one recurring task that annoys you. For me it was writing migration files. Automate just that. Don't generalize yet.

3. After two weeks, add a chat window for architecture questions only. Keep code out of it. Notice whether your decisions get faster or just more complicated. If more complicated, you're asking it to do too much.

4. Add agents only when you have a test suite you trust. Agents without tests are a liability.

## The Real Metric

People ask me how much faster I am now. I honestly don't know, and I think the question is wrong. I ship roughly the same number of features per
