# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend afternoons writing the same boilerplate: API route handlers, form validation schemas, repetitive test cases. It was necessary work, but it left little energy for the parts of coding I actually enjoy—designing systems and solving edge cases.

I integrated large language models into my development workflow to handle the repetitive parts while I keep final authority over architecture and review.

## My setup

- **GitHub Copilot** inside VS Code for inline completions as I type
- **Cursor** for multi-file refactoring and chat-based codebase navigation
- **Claude** for architecture discussions and complex refactoring plans
- **ChatGPT** for generating test data and translating cryptic error messages into plain English

These tools are interchangeable; the specific brand matters less than having one assistant that can read your codebase and one that can reason about design.

## What actually changed

Accepting AI suggestions is not the same as writing code faster. The real gain comes from reducing context-switching and blank-page paralysis.

Writing a standard CRUD endpoint used to take me about 45 minutes, including route definition, validation, database query, and response shaping. With AI generating the first draft from my existing patterns, that same endpoint now takes roughly 12 minutes. I still review every line, run the test suite, and verify error handling, but the blank screen is gone.

Unit test coverage for a new payment module went from 0% to roughly 80% in under an hour. I prompted for edge cases I would have postponed—expired cards, network timeouts, duplicate IDs—and then wrote the implementation to satisfy those tests.

Refactoring a 600-line utility file into smaller, named modules took about 20 minutes with AI-assisted find-and-replace across files. Manually, I estimated that same refactor would take two hours and introduce at least one missed import.

## My workflow

**1. Load context first.**  
Before asking for anything, I open the relevant folder in Cursor or paste the surrounding files into the chat. The model needs to see imports, type definitions, and naming conventions or it will invent patterns that clash with the rest of the project.

**2. Request small units, not whole features.**  
I ask for one function, one hook, or one validation schema at a time. I review it, run it, and only then ask for the next piece. Full-feature generation tends to produce code that looks correct but fails under real data.

**3. Write tests before implementation.**  
I prompt the model for failing tests based on the requirements, then ask for code that makes them pass. This keeps me from accepting AI output that works in isolation but breaks integration.

**4. Translate errors, don't just fix them.**  
When a stack trace appears, I paste it into the chat and ask for the most likely causes in plain language. The model often points to a dependency version mismatch or a missing environment variable faster than I would find it by reading documentation.

## The limitation

AI writes confident, plausible code that is sometimes subtly wrong. It will use a deprecated method, ignore a security constraint, or handle an error by swallowing it silently. I treat every suggestion as a draft from a junior developer who needs senior review. The time I save on typing is partially re-spent on verification, and I never merge AI-generated code without running the full test suite.

## Bottom line

AI does not replace engineering judgment. It removes the friction of starting and the tedium of repetition. The code still ships because I wrote the tests, reviewed the logic, and accepted responsibility for what goes to production.
