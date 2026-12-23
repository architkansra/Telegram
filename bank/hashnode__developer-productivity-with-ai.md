# Developer productivity with AI

# How I Cut My PR Cycle Time From Three Days to Four Hours With AI (Without Losing Control)

I used to think of myself as a fast developer. Then I looked at the numbers. My pull requests sat open for an average of three days before merge. Not because the code was complex, but because I was slow at the unglamorous parts: writing tests, updating docs, chasing down edge cases I missed in review.

I now merge most PRs the same day. Here's what actually changed.

## The bottleneck was never typing code

When I audited my week, I found I spent maybe 30% of my time writing new logic. The rest went to: writing tests for that logic, debugging why a test failed, reading error logs, summarizing what a PR does for reviewers, and rewriting code after review comments.

AI tools helped with the 70%, not the 30%. That distinction matters. If you're measuring productivity by lines of code written, you'll optimize the wrong thing.

## My actual setup

I use three tools, each for a specific job.

**GitHub Copilot in VS Code** handles boilerplate and test scaffolding. The key is that I stopped accepting full suggestions. I accept partial completions — usually one or two lines at a time — and I keep my hands on the keyboard. Full-block acceptance is where hallucinated imports and subtle bugs creep in. Partial acceptance forces me to read every line.

**Claude for PR descriptions and review prep.** I paste the diff and ask for a summary structured as: what changed, why, risk areas, and how to test. I then edit the output. This cut my PR description time from 15 minutes to 2, and reviewers say the descriptions are clearer than my old ones. The risk areas section is the part I never used to write at all.

**Cursor for refactoring.** When a function grows past 60 lines, I select it and ask for a refactor with constraints: keep the same signature, split into helpers, no behavioral changes. I then run the existing tests. If they pass, I trust it. If not, I revert and do it manually.

## The test-first shift

The biggest productivity gain came from changing *when* I use AI. I used to write code first, then ask AI to write tests. That produced tests that confirmed my assumptions.

Now I write a test case in plain English as a comment, ask AI to implement the test, then implement the code myself. The AI test often catches edge cases I hadn't considered. I've caught at least a dozen off-by-one errors this way on a single project.

My test coverage went from 62% to 89% over four months. More importantly, production bugs dropped by roughly 40%.

## The honest limitation

Here's the trade-off nobody mentions: AI makes me faster at shipping code I don't fully understand. Twice in the past year I merged PRs where I accepted AI-suggested error handling I couldn't explain during a post-incident review. Both times the code worked, but I couldn't defend the design decisions when asked.

My fix was a rule: any AI-generated code I can't explain line-by-line to a colleague doesn't get merged. This slows me down on complex sections, but it's the right trade. Productivity that can't be defended isn't productivity — it's debt with a delay.

## What I'd skip

- **Chat-based code generation for entire features.** The output looks impressive but requires so much review that I save no time. I use chat only for isolated functions under 30 lines.
- **AI code review bots on every PR.** They produce noise. I tried one for a month; it flagged 40 style issues and missed the one actual logic bug.
- **"Vibe coding" without tests.** Speed without tests is just faster failure.

## Measuring it

I track three numbers weekly: PR cycle time, test coverage, and escaped defects. I don't track lines of code or commits — those reward volume over correctness.

Six months ago: 72-hour cycle time, 62% coverage, 3 escaped defects per month.
Now: 4-hour cycle time, 89% coverage, under 1 escaped defect per month.

The tools didn't make me a better developer. They gave me back the hours I was losing to mechanical work, so I could spend them on the parts that actually need a human.
