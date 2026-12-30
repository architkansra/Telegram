# Freelancing with AI agents

# How I Actually Freelance With AI Agents (Without Losing Quality or Clients)

I've been freelancing for about seven years, and for the last two I've rebuilt most of my workflow around AI agents. Not as a gimmick. As a second set of hands that never gets tired of boilerplate. I still write every line of code that ships, but the shape of my day has changed dramatically.

This is what that looks like in practice, including the parts that are worse.

## What "agent" means in my workflow

I'm not talking about chatbots where I paste a snippet and get a snippet back. I mean agents that can read my repository, run commands, edit multiple files, and execute a test suite before handing control back to me. Concretely, that's tools like Claude Code, Cursor's agent mode, and Aider. They share a few traits that matter: they operate inside my project directory, they can see git history, and they can iterate against a failing test rather than just guessing once.

That last point is the difference between useful and useless. A model that proposes code and stops is a autocomplete on steroids. A model that proposes code, runs `npm test`, reads the failure, and tries again is doing something I'd otherwise do myself forty times a day.

## A concrete example from last month

A client needed a webhook ingestion service: receive events from a third-party API, validate signatures, dedupe by event ID, write to Postgres, and expose a retry queue for failed processing. Straightforward, maybe 12-15 hours of focused work the old way.

I started by writing the contract myself: an OpenAPI-ish spec in a markdown file, the database schema, and a `README` section describing failure modes. That took 90 minutes and is the part I would never delegate, because it's where judgment lives.

Then I pointed the agent at the repo with a prompt like: "Implement the webhook handler per `docs/webhook-spec.md`. Use the existing Express app structure in `src/app.ts`. Add tests in `tests/webhook/`. Run `pnpm test` after each meaningful change."

It produced a working first pass in about six minutes. The signature verification was correct, the dedupe logic was correct, and it had added a transaction around the insert that I hadn't explicitly asked for. Good agent.

Then the honest part: I spent two hours reviewing. It had used `any` in three places, the retry queue used an in-memory array instead of the Redis instance we already had configured, and it invented a config key that didn't match the rest of the codebase. None of these were catastrophic. All of them would have been embarrassing to ship.

I fixed them, tightened the types, pointed it at the Redis module with a follow-up prompt, and had it rewrite the tests to cover the signature failure case it had missed. Total elapsed: roughly three hours. Client billed at my normal rate. I didn't discount.

## The workflow I actually use

**1. I write the spec first.** Always. A page of markdown describing inputs, outputs, error cases, and constraints. If I can't write it, I don't understand the task yet, and no agent will save me from that.

**2. Small, scoped prompts.** "Implement the webhook handler" works if the spec is good. "Build me the whole feature" does not. I break work into pieces the agent can verify: one endpoint, one migration, one test file.

**3. Verification is mandatory.** Every change goes through tests, typecheck, and lint. I have a `pnpm verify` script that runs `tsc --noEmit`, `eslint`, and the full test suite. The agent runs it. I run it again after. Trust, but run the checks yourself.

**4. I read every diff.** Line by line. This is non-negotiable and it's where my real time goes. The agent is fast at writing; I am slow at reading carefully, and that's the correct allocation.

**5. Commit in small chunks.** One logical change per commit, authored by me. If something breaks in production, I want a clean git bisect, not a 400-line agent commit titled "implement webhook".

## What it's actually good at

- Boilerplate I've written a hundred times: CRUD endpoints, Zod schemas, migration files, test scaffolding.
- Refactors with a clear mechanical rule: "rename `userId` to `accountId` across `src/` and update tests."
- Exploring an unfamiliar codebase: "where does request authentication happen, and what does the middleware attach to the request object?"
- Generating the boring parts of documentation: parameter tables, example payloads.

## What it's bad at

- Knowing what the client actually wants. It will build exactly what I describe, including my mistakes.
- Architecture decisions that depend on future requirements. It optimizes for the spec in front of it.
- Performance work. It writes correct O(n²) code cheerfully.
- Anything touching money, auth, or data deletion without heavy supervision.

## The honest limitation

The trade-off no one mentions: **the agent shifts effort from typing to reviewing, and reviewing is cognitively more expensive than it looks.** After a long session of agent-assisted work, I'm more drained than after writing the same code by hand, because I'm constantly auditing output I didn't generate. My mitigation is to cap agent-heavy work at about four hours a day and do manual, design-heavy work in the remainder. If I push past that, my review quality drops and I start approving things I shouldn't.

There's also a client-trust dimension. I don't tell clients "an AI wrote this" as a selling point, and I don't hide it either. If asked directly, I say I use AI-assisted tooling the same way I'd use a powerful IDE, and that I review everything. The ones who care about quality have never objected. The ones who would have objected were probably going to be difficult clients anyway.

## Pricing and positioning

I haven't lowered my rates. The time I save doesn't go to the client as a discount; it goes to me as margin, and partly to doing better work (more tests, better docs) than I could afford to do before. I'm careful not to sell speed as the value proposition. The value is that a solo freelancer can now deliver what used to require a small team, with the same quality bar. That's a genuine, durable advantage, and it's the reason I'm not worried about the work drying up.

## If you're starting out

Pick one tool and learn it deeply. Claude Code if you live in the terminal, Cursor if you want
