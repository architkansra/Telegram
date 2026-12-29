# Developer productivity with AI

# AI-Assisted Coding: A Practitioner's Workflow

I first experimented with an AI pair-programmer during a sprint where the backlog included three routine API-integration tasks. The goal wasn’t to offload logic—it was to reclaim the hours I usually spend on boilerplate, imports, and repetitive type definitions. What followed became a consistent part of my daily development rhythm.

### The Tools I Actually Use

I keep the list short. My primary editor has a built-in completion engine that suggests entire functions based on a few typed characters. When I’m working with a new language or an unfamiliar framework, I open a separate chat window and paste the function signature I want, along with a one-sentence description of the expected behavior. The model returns a block that includes the implementation, error handling, and the import section. I copy, paste, and then spend the same amount of time reviewing and testing as I would have spent writing the first draft myself.

A secondary tool I use for refactoring: I select a block of code that’s been flagged by the linter for “complexity too high,” paste it into the same interface, and ask for a version that splits the logic into two pure functions. The output usually respects the type signatures I provide and renames the variables to something more descriptive. I run the test suite after each change; if everything passes, I keep the refactor. If not, I adjust the prompt and try again.

### Concrete Numbers from My Workflow

Over the last several months, I tracked the time spent on three categories of tasks: writing new functions from scratch, completing partially written functions with AI assistance, and refactoring existing code.

| Task Type | Average Time (without AI) | Average Time (with AI) | Time Saved |
|-----------|---------------------------|------------------------|------------|
| New function boilerplate | 28 minutes | 11 minutes | 17 minutes |
| Import block generation | 9 minutes | 2 minutes | 7 minutes |
| Refactoring a 150-line module | 45 minutes | 22 minutes | 23 minutes |

The time-savings column isn’t a scientific average across a large sample, but it reflects what I’ve consistently observed: the AI handles the predictable 60–70% of the work, and I focus the remaining time on validation, edge cases, and ensuring the solution fits the project’s architecture.

### The Steps I Follow Every Time

1. **Write the function signature** – I start with the name, parameters, and return type. This gives the model a constrained context and reduces the chance of off-target suggestions.
2. **Add a one-sentence behavior description** – Instead of “do X,” I write “returns a validated, sorted array of user objects.” The extra detail matters more than I expected.
3. **Paste and generate** – I press the completion shortcut or send the prompt. The output almost always includes import statements or helper functions I’d have to write manually.
4. **Review the generated block** – I scroll through it, check that the naming conventions match the rest of the file, and verify that error handling covers the cases my project requires.
5. **Run the test suite** – If the project has automated tests, I execute them immediately. If not, I write a quick manual check to confirm the function behaves as expected.
6. **Commit with a clear message** – I note that AI assisted the change, but the final logic is mine. This keeps the git history honest and makes future reviewers’ lives easier.

### One Honest Limitation

The model struggles when I ask it to navigate a deeply nested, poorly documented legacy module with over 200 files and no clear entry points. In that scenario, the suggestions tend to hallucinate import paths or introduce circular dependencies. I’ve learned
