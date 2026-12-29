# AI agents

# What an AI Agent Actually Does for Me

I stopped treating AI like a search box. I hand it a task and let it work.

An agent loops: plan, act with tools, observe, adjust. My simplest setup is a Python script wrapping a model with three tools—read_file, run_tests, write_diff. I give it a scoped repo (under 2,000 lines), a failing test name, and a single sentence of goal.

Steps I follow:

1. State the acceptance test.
2. Cap tool calls at 25.
3. Require it to print a plan before editing.
4. Review the diff, run tests myself, then merge or revert.

On a good run, a 45-minute bug fix costs 8 minutes of my attention. On a bad run, it invents a file path and I spend 15 minutes chasing it.

Honest limitation: agents amplify whatever test coverage exists. With no tests, they optimize for "looks plausible," not "works." I only unleash them where pytest already passes on the main branch.

Small loops, hard limits, human review.
