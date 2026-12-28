# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Breaking Things

I let an AI write a database migration once. It added the column, skipped the index, and the query slowed to a crawl under load. That mistake taught me the rule I still follow: AI writes the draft, I own the contract.

Here is the workflow I use every day, the tools I trust, and where I draw the line.

## My setup

I write code in VS Code with GitHub Copilot enabled for inline completions. For larger refactors that span multiple files, I switch to Cursor because it indexes the whole repository and can reason across folders. When I work on proprietary code that cannot leave my machine, I run a local model through Ollama and connect it to Continue in VS Code.

I keep model temperature low—around 0.2—so the output is deterministic. I never let AI commit directly to the main branch. Every suggestion lands in a feature branch first.

## The workflow

**Step 1: Define the interface before asking for code.**  
I write the function signature, the type definitions, or the failing test first. Then I ask the AI to implement the body. This forces me to think about inputs, outputs, and error cases before the AI generates anything.

**Step 2: Paste context, not just the prompt.**  
I copy the relevant file, the related interface, and the last three call sites into the chat window. A prompt without context produces plausible-looking code that imports nonexistent methods. With context, the AI matches the project’s naming conventions and error-handling style.

**Step 3: Review in small chunks.**  
I accept suggestions in blocks of no more than 40 lines. If I accept a 300-line block without reading it, I miss the one line that mutates a shared object or opens a connection without closing it.

**Step 4: Run the test suite immediately.**  
If I do not have a test for the code I just accepted, I write one before moving on. AI-generated code often looks correct but handles edge cases poorly—empty arrays, null responses, or concurrent writes.

## What I delegate versus what I write myself

I let AI handle:
- Boilerplate: DTOs, validation schemas, repetitive CRUD endpoints
- Test data: Mock objects and factory functions
- Regex patterns: I verify them with a few sample strings
- Documentation: Docstrings and README examples

I never let AI write:
- Authentication and authorization logic
- Cryptography or secret handling
- Database schema changes that involve data migration
- Concurrency primitives or thread-safe structures

For those, I write the code myself and use AI only to review it for obvious mistakes.

## The numbers I track

Before I used AI this way, I spent roughly half my coding time on boilerplate and test scaffolding. Now that portion is closer to 15 percent. The time I save goes into edge-case testing and code review instead.

I also track review time. AI-written code takes me longer to review than code I wrote from scratch because I have to verify intent, not just syntax. I budget an extra 20 percent of review time for AI-assisted pull requests.

## The trade-off

The biggest risk is skill atrophy. When I accept too many suggestions without typing the code myself, I stop remembering the standard library functions and language patterns I used to know by heart. I counteract this by writing one feature per week completely without AI assistance, just to keep my fundamentals sharp.

AI is a force multiplier for speed, but it is not a replacement for judgment. The code still runs on my name, so the review stays mine.
