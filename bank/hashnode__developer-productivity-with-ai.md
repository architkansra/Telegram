# Developer productivity with AI

# AI Didn't Replace My Coding—It Changed What I Spend Time On

The first time I let an AI write a database migration, it created a table with the wrong column type and silently dropped an index. I caught it during review, but the mistake cost me an hour of rollback and cleanup. That failure taught me something useful: AI is a force multiplier for implementation, not a replacement for judgment.

Here is the system I use to ship code faster without shipping bugs.

## The workflow

I break every task into four steps. Skipping any one of them defeats the purpose.

**Step 1: Write the spec in comments first.**  
Before I ask for any code, I type a plain-language description of what the function should do, what inputs it accepts, and what errors it should raise. I write this directly in the editor as comments. The AI uses those comments as constraints, which cuts down on hallucinated behavior.

**Step 2: Generate tests before implementation.**  
I ask the AI to write unit tests based on the spec. I run them. They fail. Then I ask for the implementation. This is test-driven development with an AI pair programmer. The tests act as a safety net; if the AI changes something subtle, the tests catch it.

**Step 3: Generate code in small chunks.**  
I never ask for an entire file at once. I ask for one function, one hook, or one middleware component at a time. Smaller outputs are easier to review, and they fit better inside the model's context window without losing track of the requirements.

**Step 4: Review every line.**  
I read the output as if a junior developer wrote it. I check variable names, error handling, and edge cases. If something looks off, I ask for a rewrite rather than patching it myself.

## Concrete numbers from my work

These are not promises; they are measurements from my own projects over the last few months.

- **Boilerplate:** A standard CRUD controller with validation and error handling used to take me about three hours. With the workflow above, I finish it in twenty-five minutes.
- **Unit tests:** I wrote fifteen test cases for a payment-calculation module in ten minutes. Manually, that same set took me forty-five minutes.
- **Regular expressions:** A complex URL-parsing regex that used to take me twenty minutes of trial and error now takes two minutes. I still test it against a dozen sample strings before committing.
- **Documentation:** I generate API docstrings from the code itself. What used to be an end-of-week task now happens as I write each function.

## Tools I keep in my editor

I use three categories of tools, and I swap them out as they change. The category matters more than the brand.

1. **Inline autocomplete** – an AI extension that suggests code as I type. I accept maybe twenty percent of suggestions, but even the rejected ones save me from typing boilerplate.
2. **Chat interface** – a separate window where I paste an error message and ask for possible causes. I treat the answer as a hint, not a solution.
3. **Terminal assistant** – a tool that translates plain English into shell commands. I never run a generated command without reading it first.

## The honest limitation

The trade-off is review debt. AI writes code faster than I can verify it, so I spend more time reading diffs than I used to. If I skip review to move faster, technical debt accumulates twice as quickly. Speed without review is just a faster way to break production.

## What I do not use it for

I do not ask AI to teach me a new programming language from scratch. It tends to teach idioms from the wrong version or mix patterns from multiple languages. I also do not use it for security-critical code, such as authentication logic or encryption. For those
