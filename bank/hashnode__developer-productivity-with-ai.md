# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend hours writing boilerplate before I could reach the actual logic. Now I let AI draft the mechanical parts while I focus on the decisions that break production. The difference is not speed alone; it is that I stay in the problem longer instead of getting lost in syntax.

## My setup

I use VS Code with GitHub Copilot for inline completions, Cursor for multi-file refactors, and ChatGPT for architecture questions. I run ripgrep before I ask anything, because AI cannot see what is already in my repository unless I show it. My rule is simple: AI writes the first draft, I write the final review.

## The workflow I follow

**Step 1: Define the contract first.**  
I write a failing test or a type signature before I open the chat. If I cannot describe the input and output, I do not ask the AI to generate anything.

**Step 2: Prompt with constraints.**  
I paste the surrounding file, the function signature, and a short list of rules: return type, error handling style, and which libraries are already installed. I never ask for a whole feature at once. I ask for one function, one hook, or one middleware at a time.

**Step 3: Review every line.**  
I accept suggestions line by line. If I cannot explain what a line does to a teammate, I delete it and write it myself. This takes longer than blindly accepting, but it prevents the kind of subtle bug that shows up three weeks later.

**Step 4: Run the test, then paste the error.**  
If the test fails, I copy the error message and the generated code back into the chat. I do not guess at the fix. Usually one or two rounds of this is enough.

**Step 5: Commit only when I own it.**  
Before I commit, I read the diff as if I wrote every character myself. If I find a section I do not understand, I rewrite it.

## What the numbers look like

In a typical feature file, AI generates about 60 percent of the tokens, but I touch 100 percent of them during review. I save roughly twenty to thirty minutes per medium-sized component. The time I save goes into writing edge-case tests, not into starting the next ticket.

I keep context small. When I ask for edits, I paste no more than three hundred lines at a time. Larger contexts make the model lazy and more likely to miss a null check or an off-by-one error.

## The honest limitation

AI is excellent at syntax and common patterns, but it does not know my production database schema or the undocumented quirk in our legacy authentication service. It also hallucinates API endpoints that look real but do not exist. Because of that, I still write integration tests by hand, and I never let AI touch security-critical code without a second human review.

The trade-off is clear: I move faster on the easy parts, but I cannot outsource the parts that actually matter.
