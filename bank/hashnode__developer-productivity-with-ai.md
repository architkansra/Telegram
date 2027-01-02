# Developer productivity with AI

# How I Use AI Tools to Ship More Code Without Losing My Judgment

I started treating AI coding assistants as a second pair of hands rather than an autopilot. That framing changed everything about how I measure their value.

## The setup I actually use

I keep three tools in rotation and route work by task, not by loyalty.

- **GitHub Copilot** in VS Code for inline completions while typing. I accept roughly 40% of suggestions. The rest I reject because they hallucinate APIs or miss types. That accepted 40% still cuts boilerplate time by about half for CRUD handlers, DTOs, and test scaffolding.
- **ChatGPT** for "explain this stack trace" and "draft a migration plan." I paste the error, ask for three possible causes, then verify each by reading the relevant source. Its value is enumeration, not authority.
- **Claude** for refactoring files over 800 lines. Its long context window handles entire modules. I ask it to rename a concept across files, review the diff, then run the test suite. Roughly one in three suggestions needs manual correction, usually around null handling and edge cases.

I did not replace any of them with a single "best" tool. Each fails at different tasks, and pretending otherwise wasted more time than it saved.

## The workflow that changed my throughput

Before: feature branch, write code, write tests, manual review, PR. About three days per small feature.

After: I write the interface and types first by hand. Then I let the assistant fill implementations one function at a time, with tests generated alongside. I review each function before moving on. Then I run the suite, fix failures, and self-review the diff against a checklist: naming, error handling, logging, security.

Measured over a quarter of similar-sized features, median cycle time dropped from three days to about one and a half. Bug rate in QA stayed flat, which tells me the speed gain came from mechanical work, not from cutting corners.

## Where it slows me down

AI is reliably bad at three things in my codebase.

1. Domain logic with implicit rules that live in Slack threads, not docs.
2. Performance tuning: suggestions optimize for readability, not allocation.
3. Anything touching auth, payments, or data deletion, where one wrong line is expensive.

My rule: if a change affects money, identity, or deletion, I write it by hand and require a human review. The assistant never commits to those paths.

## The honest limitation

The biggest risk is skill atrophy. When completions are good, I stop reading docs. I caught myself unable to write a reducer from scratch after months of accepting generated reducers. I now run a no-assist day each week: one task, no completions, documentation only. It is slower and slightly painful, and it keeps the fundamentals intact.

## Closing

AI
