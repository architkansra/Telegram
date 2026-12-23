# Developer productivity with AI

# How I Actually Use AI to Ship More Code (Without Losing My Mind)

I used to spend the first hour of every morning staring at a blank file, trying to name a function. Not writing logic — just naming things and scaffolding. That hour is gone now, but not because I got faster at typing. I changed how I use AI inside my editor, and I stopped treating it like a search engine.

Here is the setup that stuck after months of trial and error.

## The 80/20 Split That Works for Me

I divide AI usage into two buckets: **completion** and **conversation**. Completion is the inline ghost text. Conversation is the chat panel. Mixing them is where most people waste time.

- **Completion (Copilot-style inline):** boilerplate, test stubs, repetitive CRUD handlers, regex I would otherwise Google. I accept roughly 60% of suggestions and reject the rest without reading them twice.
- **Conversation (chat panel):** refactoring plans, "what's wrong with this stack trace," and explaining unfamiliar libraries. I paste the code plus the error, not just the error.

The split matters because completion is cheap and fast, while conversation is expensive in context. If I ask the chat panel to write a whole feature from scratch, I spend more time correcting it than I saved.

## A Concrete Workflow for a New Endpoint

Say I need a `POST /invoices` endpoint. My steps:

1. Write the route signature and a one-line comment describing the business rule.
2. Let inline completion fill the handler shell.
3. Move to the chat panel and paste: the shell + the Zod schema + "add validation for line items, reject negative quantities, return 422 with field errors."
4. Run the generated tests, fix the one edge case it missed (empty invoice array).
5. Read the diff line by line before committing.

Total time: about 12 minutes. Before AI, the same endpoint took me 45–60 minutes including tests. The gain is not typing speed — it is that I never start from a blank file anymore.

## The Rules I Actually Follow

1. **Never accept a suggestion I cannot explain.** If I cannot state why the code is correct, I rewrite it by hand. This single rule has caught three bugs that would have shipped.
2. **Keep prompts under 400 tokens when possible.** Long prompts dilute focus. I paste the relevant function, not the whole file.
3. **Use AI for tests, not for assertions I have not thought through.** I write the test name and the expected behavior first; AI fills the arrange/act. If it invents an assertion I did not ask for, I delete it.
4. **Disable suggestions in security-sensitive files.** Auth middleware, crypto helpers, and anything touching payment tokens. I type those by hand and review twice.

## Where It Still Fails Me

AI is bad at stateful logic across multiple files. If a change touches the database schema, the ORM model, and two services, the chat panel will confidently update one file and forget the others. I have learned to treat multi-file changes as manual work with AI only helping per-file.

It also over-indexes on happy paths. Every generated test suite I have accepted needed at least one added case for "what if this is null" or "what if the network times out." The limitation is real: AI optimizes for plausible code, not for the bug that will page you at 3 a.m.

## The Honest Trade-off

The trade-off is review load. I ship more code, but I also read more code. My PRs are larger and faster, which means reviewers — including future me — have more to verify. I compensate by keeping AI-generated changes in small commits with descriptive messages, so a bisect is still possible.

## If You Are Starting Today

Start with one file type: test files. Let AI generate the boring scaffolding for a week. Measure whether your coverage actually rises. If it does, expand to boilerplate handlers. If it does not, your bottleneck is not typing — it is design, and AI will not fix that.

That is the part nobody puts in the marketing copy: AI multiplies whatever you already are. If your design is unclear, you will just produce unclear code faster. The productivity gain shows up only after you have a clear picture of what you are building.
