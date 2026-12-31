# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I once spent an afternoon debugging a regex that an AI wrote for me. It matched everything except the one pattern I actually needed. That taught me the rule I still follow: AI writes the draft, I own the production code.

Here is how I use AI tools in my daily development work, the numbers I track, and the one trade-off I cannot ignore.

## My actual stack

I keep three tools in rotation. GitHub Copilot runs inline inside my IDE for small completions. Cursor handles multi-file refactors and searching across a codebase. I use Claude through its web interface for architecture decisions and for explaining legacy code I did not write. I do not switch between them randomly; each tool has a specific job so I do not waste context switching.

## A concrete workflow example

Last month I inherited a payment calculator with no tests and three nested conditionals. My old approach would have been to read it, rewrite it by hand, and hope I did not break an edge case. This time I did it differently:

1. I wrote three failing unit tests based on the existing behavior I could observe in the logs.
2. I pasted the function and the tests into Cursor and asked it to refactor the conditionals into a strategy pattern while keeping the public API identical.
3. I ran the test suite. Two tests passed. One failed because the AI dropped a tax rounding rule for one specific country.
4. I fixed that case manually, ran the suite again, and committed only after I could explain every line in the diff.

The manual rewrite would have taken me about two hours. The AI-assisted version took fifty minutes, but twenty of those minutes were spent reviewing and correcting the AI's output. The net time saved was real, but smaller than the raw generation speed suggests.

## Prompt patterns that actually work

Vague prompts get vague code. I use the same three templates repeatedly:

- "Write unit tests for this function before you change anything. Include edge cases for null, empty, and extreme values."
- "Refactor this code to use async/await. Keep the existing error handling and do not introduce new dependencies."
- "Explain the security implications of this diff as if I am reviewing a pull request from a junior developer."

When I ask for code, I always include the constraint "do not use libraries that are not already in this file." Without that, AI tools frequently invent helper functions or import packages that do not exist in my project.

## The numbers I track

I do not measure lines of code. I measure two things:

- **Time from failing test to green suite.** With AI assistance, I usually cut this by 30 to 40 percent for routine refactoring.
- **Review time per AI-generated block.** I budget one minute of careful reading for every ten lines of suggested code. If I cannot explain what a block does, I delete it and write it myself.

## The honest limitation

AI writes plausible code faster than I can verify it. The trade-off is that I spend more time reading and less time typing, which sounds like a win until I realize I am reviewing code I did not fully think through. There are days when I finish a feature and cannot explain a corner case because the AI wrote it and I trusted it too quickly. I treat every AI suggestion as a pull request from an overconfident intern: useful, but never merged without my name on it.

## A checklist I use before committing

- [ ] Every AI-generated block has at least one failing test that now passes.
- [ ] I can explain the purpose of each line in plain English.
- [ ] No invented imports or helper functions appear in the diff.
- [ ] The test suite runs green locally and in CI.
- [ ] I have run the linter and fixed any new warnings.

AI changes the speed of writing
