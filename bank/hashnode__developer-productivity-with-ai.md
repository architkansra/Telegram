# Developer productivity with AI

# How I Actually Use AI to Ship More Code Without Losing My Mind

I write software full-time, and AI coding tools have become a permanent part of my workflow. Not because they are magic, but because I finally figured out where they earn their keep and where they quietly steal hours back. This is the setup I have landed on after a lot of trial and error, with real numbers and the one trade-off I still haven't fully solved.

## My Baseline Before AI

For years my rhythm looked like this: roughly three to four meaningful features per two-week cycle, about sixty percent of my time spent on boilerplate, tests, and glue code, and the rest on actual logic. I was not slow. I was just spending most of my energy on things that felt mechanical. That gap is where AI fits.

## The Stack I Settled On

I tried to use one tool for everything and it failed. Each tool has a lane.

- **Cursor** as my primary IDE. The multi-file edit and chat-with-repo-context features are the reason I stayed.
- **GitHub Copilot** for inline completions. It is faster and less intrusive than Cursor's inline suggestions for quick line-level work.
- **Claude** for architecture discussions, refactoring plans, and explaining unfamiliar code. I paste whole files or modules and ask for a plan before touching them.
- **ChatGPT** for throwaway scripts, regex, and one-off data transformations. Disposable work where I do not need repo context.

I do not use all four every day. Most days it is Cursor plus Copilot. Claude comes in for anything touching more than three files.

## A Concrete Workflow: Adding an API Endpoint

Here is a realistic example. Adding a new endpoint to an existing Express service used to take me about forty-five minutes. Now it takes about fifteen, and the breakdown matters.

1. **Scaffold (2 minutes).** I describe the route, request shape, and response shape to Cursor's chat. It generates the controller, route registration, and a basic validation schema. I read every line before accepting.
2. **Business logic (8 minutes).** I write the core logic myself. This is the part I do not delegate, because it is where the actual thinking lives.
3. **Tests (4 minutes).** I ask Copilot to generate the test file from the controller, then I edit the edge cases by hand. It gets the happy path right about ninety percent of the time.
4. **Review and cleanup (1 minute).** I run the linter, fix naming, commit.

The savings are real but concentrated: scaffolding and tests, not logic.

## Where AI Genuinely Saves Time

- **Boilerplate and wiring.** Route files, DTOs, mapping code, config. I never hand-write these anymore.
- **Test scaffolding.** The structure and happy-path assertions. I still own the edge cases.
- **Documentation.** Docstrings and README sections written from code. I edit for tone, but the skeleton is free.
- **Regex and one-liners.** I have not memorized a regex in months and I am fine with that.
- **Explaining unfamiliar code.** Pasting a module and asking "what does this do and what is risky" beats reading line by line.

## Where It Wastes Time

This part is important because the hype skips it.

- **Hallucinated APIs.** The model will confidently call a method that does not exist in the version of the library I am using. I have lost entire afternoons to this. The fix is simple: I verify every external call against docs before running.
- **Context drift in long sessions.** After a long chat, the model starts contradicting its own earlier decisions. I restart the conversation instead of arguing.
- **Overconfident refactors.** Ask it to "clean up" a file and it will rewrite working code into something slightly different and slightly wrong. I only let it touch code when I have a specific, narrow instruction.
- **Tests that assert the implementation.** AI-generated tests often just mirror what the code does, so they pass even when the code is wrong. I write at least one test by hand for any critical path.

## The Review Tax

Every line AI produces gets reviewed. That is not optional and it is not free. My honest estimate is that I spend about twenty percent of the time I save on review and correction. Net gain is still large, but it is not the ten-times multiplier some people claim. It is more like a steady thirty to forty percent throughput improvement on mechanical work.

## One Honest Limitation

Here is the trade-off I have not resolved. AI makes me faster at producing code, but it can quietly erode my understanding of my own codebase. When I accept a generated module without fully internalizing it, I become slower at debugging it later. My compromise is a rule: I never merge code I cannot explain line by line. If I cannot, I read it until I can, even if that eats the time I saved. The speed gain is not worth losing ownership of the system.

## Rules I Follow
