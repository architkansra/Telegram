# Developer productivity with AI

# I Cut My Debugging Time in Half with AI — But Only After I Stopped Treating It Like an Oracle

For the first three weeks I used AI to write code, I got faster and worse at the same time. My output doubled. My confidence in that output was, in hindsight, misplaced. I shipped a helper function that looked correct, passed linting, and quietly mishandled empty arrays because I never asked the model what assumptions it had baked in. The bug made it to staging. That was the moment I stopped asking "can you write this" and started asking "what could go wrong with this."

Here is the workflow that actually stuck, along with the numbers I tracked and the one trade-off I still have not solved.

## What I measure

I kept a simple spreadsheet for two months. Columns: task type, estimated manual time, AI-assisted time, bugs found in review, bugs found in production. Rough averages across about 60 tasks:

- New utility functions: manual 25 minutes, assisted 12 minutes.
- Debugging a failing test: manual 45 minutes, assisted 20 minutes.
- Refactoring a module for readability: manual 90 minutes, assisted 50 minutes.
- Writing integration tests: manual 60 minutes, assisted 25 minutes.

The debugging number is the one that matters most to me. That is where AI earns its keep, not in greenfield generation.

## The workflow that works

**1. Paste the error, not the code.** When a test fails, I paste the full stack trace plus the relevant function into the model and ask: "List three plausible causes ranked by likelihood, and tell me which one you are least sure about." Ranking forces the model to commit. Asking about uncertainty surfaces the guess that should not be trusted blindly. I verify each cause against the actual data flow before touching anything.

**2. Ask for the explanation before the fix.** My prompt template is: "Explain why this fails. Then propose the smallest change. Do not rewrite the whole function." This single constraint cut my review time dramatically. Whole-function rewrites hide intent. Small diffs are reviewable.

**3. Use it as a test scaffold, not an oracle.** For a function that normalizes user input, I ask: "Generate edge cases including unicode, empty strings, whitespace-only, and oversized input." I then write the assertions myself. The model is good at enumerating cases I would forget. It is bad at knowing which ones my system actually cares about.

**4. Keep a prompt log.** I paste every prompt that produced something I shipped into a note. When a production bug traces back to AI-generated code, I read the original prompt. Almost always the prompt was underspecified. The fix is rarely "better model." It is "better question."

## Tools I actually use

- **Cursor** for in-editor completion and multi-file edits. Multi-file refactors are where it saves the most time, roughly 40 percent on a typical cleanup PR.
- **Claude** for reasoning-heavy tasks: tracing a data flow, summarizing a 400-line module I did not write, drafting a migration plan.
- **Copilot** for boilerplate: test setup, type definitions, repetitive switch cases. I treat its output as a starting point I will rewrite.
- **ChatGPT** for rubber-ducking. I explain the bug out loud in the prompt. Half the time, writing the explanation reveals the cause before the answer arrives.

I do not use any of these for security-sensitive code, auth flows, or anything touching payment logic. That is a hard line, not a preference.

## Where it still bites

The honest trade-off: AI is confidently wrong about library APIs that changed after its training cutoff. I have been handed method signatures that do not exist, dependency versions that were never released, and config options that were renamed two majors ago. The cost of trusting those is not just a broken build — it is twenty minutes of searching for a function that was never real.

My mitigation is boring: run the code before I trust it, pin dependency versions explicitly in prompts, and treat any API call I have not seen in documentation as guilty until proven. The verification tax eats some of the speed gain, which is why my net productivity improvement is closer to 30 percent than the 50 percent the raw numbers suggest.

## The habit that mattered most

I started writing a one-line comment above every AI-assisted block: `// ai: reviewed, edge case X handled manually`. It sounds trivial. It is not. It forces a pause. That pause is where most of my avoided bugs live. Speed without that pause is just faster mistakes.

If you adopt one thing from this article, adopt the pause. The tools will keep improving. The discipline is the part you have to build yourself.
