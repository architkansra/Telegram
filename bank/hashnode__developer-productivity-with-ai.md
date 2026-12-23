# Developer productivity with AI

# How I Cut My Debugging Time Roughly in Half with AI Tools (Without Trusting Them Blindly)

I once spent an entire afternoon hunting a null dereference that turned out to be a one-line off-by-one in a pagination helper. The fix took ten seconds. Finding it took four hours. That gap between "knowing the fix" and "finding where to apply it" is where most of my development time disappeared, and it's exactly the gap AI tools closed for me — once I stopped treating them like oracles and started treating them like very fast interns.

This is a write-up of the workflow I've settled on after a lot of trial and error, including the parts that quietly wasted time before I noticed.

## The stack I actually use daily

I'm not married to any single tool. The combination matters more than the brand:

- **GitHub Copilot** inside VS Code for line-level completion while typing.
- **Cursor** for multi-file refactors and "explain this repo" sessions.
- **ChatGPT (web)** for architecture questions where I want to paste a long spec and argue with it.
- **A local model via Ollama** for anything touching secrets, customer data, or proprietary algorithms. Slower, dumber, but it never leaves my machine.

The rule I follow: the closer the code is to production secrets, the more local and dumb the tool. The further away, the more I lean on cloud models with bigger context windows.

## Where the time actually went

I tracked this across roughly thirty tasks on two side projects — a Next.js app with a tRPC backend and a small Go CLI tool. Before AI, my rough split was:

- Boilerplate and wiring: ~40% of time
- Reading existing code to understand it: ~25%
- Writing tests: ~15%
- Actual novel logic: ~10%
- Debugging: ~10%

After settling into the workflow below, the split shifted to something closer to:

- Boilerplate and wiring: ~10%
- Reading existing code: ~15% (faster because I can ask for summaries)
- Writing tests: ~10% (faster generation, same review time)
- Actual novel logic: ~35%
- Debugging: ~30%

Wait — debugging went *up* as a percentage. That's the honest part. I ship more features now, so I hit more edge cases. But the *wall-clock* time per bug dropped from a median of about 45 minutes to about 20, because I stopped staring at code and started interrogating it.

## The workflow that stuck

### 1. Start with a failing test, not a prompt

Before I touch any AI tool, I write (or sketch) a test that describes the behavior I want. Sometimes it doesn't compile yet. That's fine. Then I paste the test plus the relevant file into the model and say: "Make this pass. Do not change the test."

This single habit fixed my biggest early mistake: asking AI to "implement feature X" and getting back 200 lines of plausible code that didn't match how the rest of the app worked. A test constrains the solution space enormously.

### 2. Ask for a diff, not a file

My default prompt ending became: "Show me only the changes as a unified diff. No full files." This matters because:

- I read diffs faster than full files.
- It prevents the model from quietly rewriting things I didn't ask about.
- It makes the review feel like a normal code review, which keeps me sharp.

### 3. Three-pass review before accepting

I never accept a suggestion on first read. My three passes:

1. **Does it compile and do tests pass?** Run them. If not, paste the error back and ask for a fix, but only after I've read the error myself.
2. **Does it match the repo's style?** Naming, error handling, logging conventions. AI defaults to generic patterns; mine are specific.
3. **Would I write this?** If the answer is no, I rewrite it by hand. This sounds slow but it's maybe 20% of suggestions, and it
