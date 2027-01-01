# Developer productivity with AI

# How I Ship Code Faster With AI

I used to spend entire mornings staring at a blank test file, unsure where to start. Now I start with a prompt, and the blank page never lasts more than a minute.

AI did not change what I build. It changed how quickly I get from idea to working code. Here is the workflow I use, the tools in my setup, and the one trade-off I accept.

## My AI-assisted workflow

I treat AI as a pair programmer who types fast but needs constant supervision. I never let it design system architecture, choose databases, or approve pull requests. I do let it handle the repetitive parts of implementation.

**Step 1: Turn requirements into structure.**  
Before I touch the editor, I paste a rough feature description into a chat window and ask it to break the work into file-level tasks. If I am building a checkout flow, it might suggest `cart.service.ts`, `payment.intent.ts`, and `webhook.handler.ts`, plus the interfaces between them. I edit the list until it matches my mental model, then I create the files.

**Step 2: Generate scaffolding, not logic.**  
I ask the AI to fill in the boring parts: type definitions, error handling boilerplate, API route skeletons, and basic validation. I review every line. If it suggests a library function I do not recognize, I look it up before I accept it. This step usually cuts my initial setup time by about half.

**Step 3: Write tests first, let AI suggest cases.**  
I write the test names myself—`should_reject_expired_payment_method`, `should_retry_idempotent_request`—then ask the AI to generate the bodies. It often catches edge cases I would have forgotten, like time zones or null responses. I typically end up with three times as many test cases as I would have written alone.

**Step 4: Refactor with context.**  
When a function grows past fifty lines, I paste it into the chat and ask for a refactor that keeps the same public interface. I accept the suggestion only if the diff is smaller than the original and the logic remains obvious to someone reading it six months later.

**Step 5: Document the why, not the what.**  
I ask the AI to write inline comments only for non-obvious business rules. For everything else, I write the names so clearly that comments are unnecessary. For README files, I use AI to draft the installation and usage sections, then I rewrite them in my own voice.

## Tools I keep in my setup

I use two things consistently:

- An AI-enabled IDE with inline autocomplete. It suggests the next ten lines as I type, which keeps me in flow because I do not have to switch windows to look up syntax.
- A separate chat model for larger tasks: architecture sketches, test generation, and refactoring prompts. I keep a text file of reusable prompts so I do not rewrite them every time.

I do not chase every new release. My setup has stayed stable because the underlying pattern—generate, review, edit, test—works regardless of which model is behind the interface.

## The honest limitation

AI writes plausible code faster than I can verify it. I estimate that I spend roughly twenty percent of the time I save reviewing and correcting AI suggestions. The worst cases are subtle: a deprecated method name, a nonexistent library import, or an async function missing `await`. The code looks correct at a glance, but it fails in production under specific conditions. Because of that, I never merge AI-generated code without running the full test suite and reading the diff line by line.

## What actually changes

Shipping faster does not mean shipping more features without thinking. It means I spend less time on boilerplate and more time on decisions that actually matter: data modeling, error recovery, and user experience.
