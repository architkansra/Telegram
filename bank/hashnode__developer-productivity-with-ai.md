# Developer productivity with AI

# How I Cut My Feature Cycle from 5 Days to 2 Without Trusting AI Blindly

I've been writing production code for about eight years, and for the last two I've been using AI assistants on almost every task that touches a keyboard. Not as a magic wand. As a very fast, very confident junior developer who needs supervision.

That framing matters, because the teams that get the biggest productivity gains from AI are the ones that treat it exactly like that. The teams that get burned are the ones who treat it like an oracle.

Here's what actually moved the needle for me, and what didn't.

## The numbers, first

Before I changed anything, a typical small feature in our codebase took roughly five working days: half a day understanding the ticket, a day scaffolding, two days writing and revising logic, half a day on tests, half a day on review fixes. After six months of deliberate workflow changes, the same class of feature lands in two days. Review cycles dropped from three rounds to one. I didn't work more hours. I worked differently.

The change came from three specific habits, not from any single tool.

## Habit one: spec before prompt

The biggest mistake I made early on was opening a chat window and typing "build me a rate limiter for this API." The output would look plausible, I'd paste it in, and then spend an hour untangling assumptions that weren't mine.

Now I write a spec first, even for small things. Five to ten lines in a scratch file:

```
Goal: limit each API key to 100 requests per minute
Storage: Redis, key = ratelimit:{apikey}:{window}
Window: sliding 60s
On exceed: 429 with Retry-After header
Bypass: internal service keys
```

Only then do I hand the spec to the assistant. The output quality difference is dramatic. The model stops guessing intent and starts implementing a contract. I review against the contract, not against vibes.

This takes an extra two minutes up front and saves roughly thirty minutes of revision per task. The spec also becomes the PR description, which reviewers appreciate.

## Habit two: tests first, always

I generate the implementation and the tests in separate passes. First I ask for tests based on the spec. I read them carefully, fix the ones that assert the wrong behavior, then ask for implementation that makes them pass.

Why separate? Because when you ask for both at once, the model writes tests that mirror its own implementation. They pass trivially and catch nothing. Separate passes force the tests to be independent statements of intent.

I also keep one hard rule: I write at least one edge case test myself, by hand, before accepting the AI's test suite. Things like "what happens when the Redis connection drops mid-window" or "what if the API key contains a colon." These are the tests the model skips because they require knowing the codebase's specific failure modes.

## Habit three: one file at a time

Early on I'd ask for a full feature across four files in one prompt. The result was internally consistent but subtly wrong in three places, and I'd miss one because I was reviewing too much surface area.

Now I do one file per prompt, in dependency order. For a new endpoint that means: schema/types first, then repository layer, then service logic, then controller, then tests. Each step I paste the previous step's confirmed code back in as context. Slower per prompt, faster overall, because the review surface stays small enough that I actually catch errors.

I've found that four hundred lines of generated code in a single response is about my personal ceiling for careful review. Above that, my error rate climbs steeply. Your number may differ. Find it and respect it.

## The tools I actually use

I've tried several assistants. The honest answer is that the specific tool matters less than the workflow around it. That said, I have opinions.

For inline completions inside the editor, I use whatever ships with my IDE. For conversational work, I keep a browser tab open to a general-purpose model and paste context manually. Manual pasting is slower but forces me to curate context, which improves output quality more than any tool feature I've tried.

I don't use autonomous agents that write and run code unattended. I've tried them on three separate occasions. Each time they produced working code that solved the wrong problem, and the cost of understanding what they did exceeded the cost of writing it myself. That may change. For now, the human-in-the-loop cost is worth paying.

## The trade-off I accept

Here's the honest limitation: AI assistance makes me slower at writing code I don't understand. If I'm working in a language or framework I'm unfamiliar with, the assistant generates idiomatic code that I can't critically evaluate. I ship it, it works, and I have no idea why. That's technical debt with a friendly face.

My rule now: I only use AI acceleration on code I could write myself, even if more slowly. For genuinely new territory, I write by hand first, slowly, until I understand the shape of it. Then I let the assistant speed up the repetitions.

This means my productivity gain is real but bounded. I estimate maybe thirty to forty percent faster on familiar work, and zero or negative on unfamiliar work. Anyone claiming a uniform multiplier across all tasks is selling something.

## If you start tomorrow

Three things, in order of impact:

1. Write a five-line spec before every prompt. Treat the model as a contractor implementing your spec, not a colleague reading your mind.
2. Generate tests and implementation separately. Read the tests like you're reviewing a junior's work, because you are.
3. Cap your review surface. One file, or roughly four hundred lines, per generation. Find your own number and enforce it.

None of this requires a new tool or a subscription. It requires discipline, which is the part that's actually hard.
