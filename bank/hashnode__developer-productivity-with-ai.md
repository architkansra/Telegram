# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I once spent an entire afternoon tracing a null reference through three layers of middleware. The fix was one line. The problem was that I had copied the surrounding code from a tutorial and never fully understood what each layer did. That experience changed how I use AI in my workflow. I no longer let it write code I cannot explain, and I use it primarily to remove repetition, not to replace judgment.

## The tools in my setup

I work in VS Code with two AI extensions active at all times: one for inline autocomplete and one for chat-based refactoring. I also keep a separate browser tab open with a general-purpose LLM for architectural questions that are too broad for an editor plugin.

My rule is simple: if I cannot name the input and output of a function, I do not ask AI to write it. I start with a failing test, then use autocomplete to suggest an implementation. If the suggestion compiles and the test passes, I still read every line before I save the file.

## My daily workflow

Here is the exact sequence I follow for a typical feature:

1. Write a test that defines the expected behavior.
2. Ask the inline AI to suggest a function body that makes the test pass.
3. Copy the suggestion into a scratch file, not the main branch.
4. Run the test suite against the scratch file.
5. If it passes, manually type the final version into the source file, line by line, while I explain out loud what each line does.
6. Run the full test suite again.
7. Commit only when I can answer a teammate’s question about any line in the diff.

Typing the code myself, rather than pasting it, forces me to catch hallucinated API calls and incorrect variable names before they reach version control.

## What the numbers look like

Before I adopted this process, scaffolding a new REST endpoint took me roughly 40 minutes: writing the route, the controller, the service layer, and the validation rules. Now the same endpoint takes about 8 minutes. The AI generates approximately 60 percent of the boilerplate, and I write the remaining 40 percent by hand.

My average pull request size has also dropped. I used to submit 300- to 500-line diffs because I would paste large AI-generated blocks and hope for the most part they worked. Now my diffs average around 100 to 150 lines, which makes review faster and rollback safer.

## The honest limitation

The trade-off is that AI writes code that looks correct but sometimes handles edge cases incorrectly. Because the output reads with confidence, it is easy to merge a suggestion without testing the boundary conditions. I treat every AI suggestion as untrusted input until it passes my test suite, and I never commit code I cannot explain in plain English.

## What I keep in mind

AI is a force multiplier for developers who already know how to debug, test, and reason about systems. It is not a substitute for understanding the code you ship. If you use it to remove repetition while keeping yourself accountable for every line, it saves time. If you use it to avoid thinking, it creates technical debt that shows up during the next outage.
