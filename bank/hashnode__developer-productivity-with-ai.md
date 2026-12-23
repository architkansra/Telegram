# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Breaking Things)

I treat AI like a fast junior developer who never gets tired but occasionally invents APIs that do not exist. That framing keeps me honest. The productivity gains are real, but only after I stopped asking it to do my thinking for me.

## Where the time actually goes

Before AI, roughly 35% of my week disappeared into scaffolding: empty CRUD endpoints, migration files, test fixtures, CI config, and the glue between libraries. None of that work is intellectually hard. It is just slow. AI is very good at slow.

I do not measure productivity in "lines generated." I measure it in cycle time: from ticket to a reviewable pull request. On a typical feature, that dropped from about two days to under one, mostly because I stopped hand-typing boilerplate.

## The tools I actually use

- **Editor autocomplete** (Copilot-style inline suggestions) for the boring 80% of a function.
- **A chat assistant** (Claude or ChatGPT) for explanations, refactors, and "why is this stack trace lying to me."
- **Repo-aware search** when I need to understand a codebase I did not write.

I keep them separate on purpose. Autocomplete optimizes for speed; chat optimizes for reasoning. Mixing the two modes in one prompt usually produces mush.

## My concrete workflow

1. **Write the spec in comments first.** Before any AI touches the file, I write a short docstring or comment block describing inputs, outputs, edge cases, and failure modes. This is the single highest-leverage habit I have. If the spec is vague, the generated code will be confidently wrong.
2. **Generate tests before implementation.** I paste the spec into chat and ask for a test suite covering the happy path, two edge cases, and one failure case. I read every assertion before running them.
3. **Let autocomplete fill the implementation.** With tests failing red, I type the function signature and accept suggestions line by line. I stop accepting the moment I cannot explain a line.
4. **Run the suite locally.** No exceptions. Green tests are the only thing that earns a commit.
5. **Review the diff as if a stranger wrote it.** I read every changed line and check for invented imports, wrong error handling, and silent broadening of types.

## Where I refuse to use AI

- **Anything touching auth, payments, or PII.** I write these by hand, slowly, with tests.
- **Architecture decisions.** AI will happily propose a microservice split for a problem that needs a function. The cost of a wrong architecture is paid for years.
- **Debugging production incidents under pressure.** The hallucination rate climbs when I am stressed and feeding it partial logs. I use it for post-mortems, not live fires.

## The honest trade-off

The limitation nobody mentions: AI makes me faster at writing code but slower at *understanding* it if I let it. There is a real risk of becoming a prompt operator who can no longer read a stack trace. The mitigation is deliberate friction. I keep a "no AI" hour each day where I read source code, write a small utility by hand, or trace a bug manually. It is slower. It is also the only thing keeping my skills from atrophying.

Net result: I ship more, the code is roughly as good, and I spend less of my evening on toil. But the judgment calls are still mine. That part does not automate, and I do not think it should.
