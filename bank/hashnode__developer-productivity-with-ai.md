# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (And Where It Slows Me Down)

I've been writing software for about eight years, and for the last two I've had an AI assistant open in a side pane on nearly every task. My output went up, but not in the ways the marketing suggests. Here's what actually changed, what stayed the same, and the one place I had to deliberately stop using it.

## The setup that works for me

I keep it simple: VS Code with GitHub Copilot inline, plus a separate chat window (Claude or ChatGPT depending on the task) for reasoning-heavy work. No custom agents, no fancy orchestrators. Two tools, two jobs.

Copilot earns its keep on **boilerplate and pattern continuation**. Generating a CRUD endpoint from an existing one in the same file. Writing the seventh similar React component. Filling in TypeScript types when I've already typed the first three. These are low-risk, high-frequency tasks, and the suggestion is right often enough that I accept it without slowing down. Roughly 30% of my keystrokes are now accepted completions.

The chat window is for **exploration, not generation**. "Here's a stack trace and the relevant code — what are three plausible causes?" or "I want to migrate this module from Express to Fastify; what's the dependency graph I should worry about?" I rarely paste code in and say "write this for me." I ask it to reason, then I write.

## Where the real time savings happen

The biggest win isn't typing less — it's **context switching less**. Before, I'd leave my editor to read docs, search Stack Overflow, or re-read a framework's source. Now I can ask a focused question and stay in flow. A task that used to take 40 minutes of tab-hopping takes 15. Across a day with 6-8 such interruptions, that compounds.

Second win: **first drafts of tests**. I write the happy-path test myself, then ask the model to generate edge cases I haven't considered. I review each one, delete the garbage (there's always some), and keep maybe 60%. Still faster than brainstorming alone, and it catches real bugs — null inputs, boundary values, race conditions in async code.

Third: ** Rubber-ducking with infinite patience**. Explaining a bug out loud to a model that responds coherently forces me to articulate assumptions. Half the time I solve it mid-explanation before the reply even loads.

## Where it actively hurts

Here's the honest part: **AI makes me lazy about reading code I didn't write.** When I accept a suggestion, I skim it. Two months ago I merged a function that looked correct but had an off-by-one in a pagination offset. It passed the tests I had. It didn't pass production. I spent four hours debugging something I should have caught in thirty seconds of careful reading.

The fix I adopted: **never accept a suggestion I can't explain line by line.** If I can't, I reject it and write it myself. This rule costs me maybe 10% of the speed gains, but it eliminated the "mystery code" problem.

Other places it hurts:

- **Debugging subtle logic bugs.** The model is confidently wrong about concurrency and state. It will tell you a race condition is fine. Trust it on syntax, never on timing.
- **Learning a new library.** It hallucinates APIs that don't exist. I've lost hours chasing methods that were plausible but fictional. For new frameworks, I go to the docs first.
- **Refactoring large codebases.** It doesn't hold enough context. It'll suggest changes that break callers three files away. I do refactors manually now, using AI only for small, local transformations.

## The metric that matters

I tracked my time for a month. Feature delivery: roughly 25% faster. Bug rate on new code: unchanged. Bug rate on *accepted AI suggestions* specifically: 40% higher than code I wrote by hand. That second number is why the "can I explain this line" rule exists.

## My recommendation

Use AI as a **fast junior developer who never sleeps but also never takes responsibility**. Let it draft, let it suggest, let it rubber-duck. You remain the engineer. Review everything like it was written by someone who doesn't understand your system — because in a real sense, it doesn't.

The productivity gain is real. The quality risk is also real. The difference between the two is just discipline.
