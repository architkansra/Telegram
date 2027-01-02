# Developer productivity with AI

# Developer Productivity with AI: A Practical Playbook for Shipping Better Code Without Losing Your Judgment

My first useful AI productivity win was embarrassingly small: generating the boring middle 80% of a CRUD endpoint so I could spend my attention on the authorization rule that actually mattered. The code was not brilliant. It was not supposed to be. It was the same controller shape, the same request object, the same validation pattern, the same error mapping I had written many times before. Once I stopped asking AI to “build the feature” and started asking it to produce a draft inside my existing conventions, the whole workflow changed.

This article is the setup I use when I want AI to make me faster without turning me into a spectator in my own codebase. It is less about magic prompts and more about where AI fits in the developer loop: understanding, drafting, verification, review, and maintenance.

## Start with a boring baseline, not a vibe

Before you add any AI tool to your workflow, measure the work you already do. Pick three or four recurring tasks and time them honestly for a couple of weeks of normal work:

- Time from ticket pickup to first meaningful commit
- Time to write a test for an existing bug
- Time to understand an unfamiliar module
- Time from PR opened to approved
- Number of review comments per PR
- Number of escaped defects found after merge

You do not need a perfect dashboard. A spreadsheet with 20 rows is enough. The point is to separate “AI feels fast” from “AI removed 18 minutes from a task I do every day.”

A good baseline also keeps you from optimizing the wrong thing. If your bottleneck is unclear requirements, AI will not fix it. If your bottleneck is waiting for review, AI may make the queue worse by producing larger PRs. If your bottleneck is flaky tests, AI-generated code will just fail faster.

## Where AI genuinely helps

The highest-leverage uses are usually not “write my app.” They are narrower, more mechanical, and easier to verify.

**1. Orientation inside unfamiliar code.**  
When I open a module I do not know, I ask the assistant to summarize the public surface, the main data flow, and the risky edges: “Explain what this service does, list the important functions, identify where errors are swallowed, and tell me what I should read first.” Then I verify against the actual files. This turns a 60-minute archaeological dig into a 15-minute map-making session.

**2. Boilerplate with your patterns, not generic patterns.**  
Give the model examples of your house style: a controller, a service, a test, an error class, a migration. Ask for the next piece to match those examples. Specificity matters. “Write a repository method” produces average code. “Write it like `UserRepository.ts`, using the same result wrapper and the same transaction helper” produces something you can actually merge after review.

**3. Test scaffolding.**  
AI is good at producing the first draft of table-driven tests, edge-case matrices, and regression tests for a reported bug. I still decide what “correct” means, but I no longer start from a blank file. A useful prompt is: “Given this function and this bug report, list the cases that would have caught it, then generate the test skeletons. Do not invent business rules; mark assumptions explicitly.”

**4. Refactoring assistance.**  
For mechanical refactors—renaming concepts, extracting helpers, converting callbacks to async flows, replacing repeated conditionals with a strategy map—AI can propose a sequence of small commits. I ask for the plan before the diff. Plans are cheap to reject; giant diffs are expensive to review.

**5. Review preparation.**  
Before opening a PR, I paste the diff and ask for a hostile review: “Find correctness bugs, missing tests, migration risks, and places where this violates our existing patterns.” It will not catch everything, but it reliably catches the embarrassing category: unused variables, inconsistent naming, missing null checks, and forgotten call sites.

**6. Documentation that stays close to code.**  
I use AI to draft README updates, ADRs, runbooks, and on
