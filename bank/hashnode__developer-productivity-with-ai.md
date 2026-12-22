# Developer productivity with AI

# How AI Actually Fits Into My Daily Coding Workflow

I don't treat AI as a code generator. I treat it as a second pair of eyes that types fast. That distinction changed how I work.

## The Setup I Actually Use

I keep a file called `ARCHITECTURE.md` at the repo root. It lists the stack, naming conventions, folder structure, and patterns I refuse to use. Before any AI session, I paste that file into the system prompt. Without it, I get generic code that fights my codebase. With it, suggestions land in the right shape about 80% of the time.

My tool split is simple:

- **Cursor** for inline edits and autocomplete while I'm in flow.
- **Claude** for refactors that span multiple files.
- **GitHub Copilot** for test scaffolding and docstrings.

Each tool has one job. Mixing them randomly created inconsistency, so I assigned roles.

## The Workflow, Step by Step

1. **Write the spec in comments first.** Three lines: goal, inputs and outputs, edge cases. If I can't write those three lines, I'm not ready to ask AI anything.
2. **Ask for a scaffold, not a solution.** I prompt: "Given this spec and the architecture file, write the function skeleton with TODOs. Do not implement logic yet." This prevents the model from committing to a design I haven't approved.
3. **Fill logic myself, then ask for review.** I implement the hard parts by hand. Then I paste the function and ask: "List three ways this could fail in production." I patch whatever comes back that I agree with.
4. **Generate tests after the code exists.** I ask for unit tests covering the edge cases from step 1. I read every test before running them. About one in five tests asserts something wrong, usually an off-by-one or a mocked assumption that doesn't match reality.
5. **Diff review is mandatory.** I read every line of the diff before committing. This takes about 12 minutes per pull request. Before AI, the same review and polish took roughly 45 minutes.

## Where AI Genuinely Saves Time

- **Boilerplate I don't want to type:** React form components with Zod validation, Express route handlers, Prisma queries. A form that took 25 minutes now takes 4.
- **Test scaffolding:** I can generate 40 unit tests in roughly 8 minutes, then spend 20 minutes fixing assertions. Doing that by hand took closer to 2 hours.
- **SQL migrations:** Describing the schema change in plain English and getting a migration draft. I still review column types and indexes manually.
- **Regular expressions:** I describe the pattern in words, get the regex, then test it against sample strings. This alone saves
