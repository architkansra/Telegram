# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing My Edge

I've been writing production code for about nine years, and for the last two I've folded AI tools into my daily workflow. The result isn't magic — I'm not producing 10x output overnight — but my throughput on a typical feature went from roughly one pull request every two days to two or three PRs a day, with fewer regressions. Here's the system I actually use, the tools, the numbers, and the one trade-off I haven't solved.

## The honest starting point

I'm a mid-level backend engineer. Most of my week is spent in a large TypeScript codebase (~400k lines) with a Node/Postgres stack, plus a smaller Python service for data pipelines. Before AI, my bottleneck wasn't typing speed. It was context-switching: reading unfamiliar modules, remembering which helper already existed, writing boilerplate tests, and drafting PR descriptions nobody reads carefully.

AI didn't remove those tasks. It compressed them.

## The setup that actually stuck

I tried a lot of tools. Most got uninstalled within a week. What survived:

- **Cursor** as my primary editor, with Claude Sonnet as the default model for chat and the agent. I still keep VS Code installed for the few extensions that don't work in Cursor, but I open it maybe once a month.
- **GitHub Copilot** running alongside, purely for inline autocomplete. I disabled Copilot chat entirely because it duplicated Cursor's chat and I kept getting conflicting suggestions.
- **Aider** in a separate terminal for large refactors across multiple files. Cursor's agent is good, but Aider's git-aware diff workflow is more reliable when I'm renaming a function across 40 files.
- **A local `.ai/` folder** in each repo with markdown files: `architecture.md`, `conventions.md`, `testing.md`. I feed these as context to the AI before asking it anything substantial. This single habit improved suggestion quality more than any model upgrade.

I also use a custom prompt file per project. It's about 80 lines and covers things like "we use zod for validation, never joi," "tests go in `__tests__` next to the file," and "prefer early returns." When I start a session, I paste it as the system context.

## Where AI earns its keep (with real numbers)

**1. Reading unfamiliar code.** When I'm dropped into a module I didn't write, I used to spend 45-60 minutes tracing call paths before making a change. Now I ask the AI to explain the flow, name the key files, and list side effects. I still read the code myself, but the orientation pass takes about 10 minutes. That's a 4-6x speedup on the most dreaded part of my job.

**2. Boilerplate.** CRUD endpoints, zod schemas, migration files, test setup. I was spending roughly 30% of my week on code that required judgment but not creativity. AI drafts these in seconds. I review them in minutes. Net savings: about 6-8 hours per week.

**3. Test generation.** This is the biggest win. I write the implementation, then ask the AI to generate tests for edge cases I might have missed. It catches null inputs, missing permissions, and off-by-one boundaries about 70% of the time. The other 30%, the tests are wrong or assert the wrong thing, so I still read every test line. But I'm writing fewer tests from scratch, and coverage on new code sits around 85% instead of the 60% I used to ship.

**4. PR descriptions and commit messages.** Trivial but real. I feed it the diff and ask for a structured description with a summary, testing notes, and rollback plan. Saves about 20 minutes per PR. Across 8-10 PRs a week, that's 2-3 hours.

**5. Debugging.** This one is mixed. For stack traces I don't recognize, AI is excellent. For logic bugs in my own code, it's mediocre — it tends to agree with whatever I suspect the problem is. I use it to generate hypotheses, then verify each one with a debugger or log. Roughly a coin flip on whether it saves time.

## The workflow I actually follow

Here's a typical feature, start to finish:

1. I read the ticket and write a one-paragraph spec in my own words. This takes 10 minutes and is the most important step. If I can't explain it simply, I don't understand it yet.
2. I paste the spec plus the relevant `.ai/` context files into Cursor chat. I ask it to propose an approach, not write code. We go back and forth 2-3 times until I'm satisfied with the plan.
3. I implement the first piece myself — usually the core logic — without AI. This keeps my understanding sharp and prevents me from blindly accepting suggestions.
4. I use AI to draft tests for what I just wrote, then review and fix them.
5. I use AI to handle the mechanical follow-ups: additional endpoints, validation, error messages, logging.
6. I run the full test suite and lint. Then I read the entire diff line by line. This step is non-negotiable.
7. I ask AI to draft the PR description. I rewrite the first paragraph in my own voice because reviewers can tell when it's generic.

Total time for a medium feature: about 4-6 hours instead of 8-10. The diff is roughly the same size. The difference is that I spent less time on orientation and boilerplate and more time on the parts that require judgment.

## The honest limitation: I'm getting slower at things I don't practice

This is the trade-off nobody talks about honestly. Six months ago I wrote a JSON parser from scratch as a coding exercise. It took me 40 minutes. Last month I tried the same exercise and it took over two hours. I had atrophied at the low-level stuff because I'd been delegating it.

The skills that fade are exactly the ones AI handles best: boilerplate, syntax details, remembering API signatures, writing basic tests. The skills that matter more over time — system design, reading code, knowing what to ask, evaluating output — are still sharp, maybe sharper because I'm doing more of them.

But I'm aware that if AI tools disappeared tomorrow, I'd be a worse developer than I was three years ago at the mechanical level. That's a real cost.

My mitigation: I keep a weekly "no-AI hour" where I solve a problem with nothing but docs and a debugger. It's humbling and useful. I also avoid AI for anything I'm learning for the first time — when I want to actually understand a new technology, I do it by hand so the knowledge sticks.

## What I'd tell someone starting out

Don't adopt everything at once. Pick one pain point — usually test writing or boilerplate — and use AI only for that for a month. Measure whether you're actually faster. Then expand.

Don't trust the output. Ever. I've merged code that looked right and was wrong.
