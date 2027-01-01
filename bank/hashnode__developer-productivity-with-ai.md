# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend entire mornings writing the same boilerplate: database models, API route handlers, and basic React form components. The logic was always similar, but the repetition slowed me down. Now I start most files with an AI pair programmer, and I treat the output as a first draft rather than a finished product.

Here is the workflow I have settled on, with the tools and numbers that actually matter.

## 1. Start with a specification, not a blank file

Before I open the editor, I write a short spec in plain language. It takes five minutes and prevents the AI from guessing wrong.

Example spec:

```
Build a REST endpoint that accepts a JSON payload with email and password.
Validate that the email is well-formed and the password is at least eight characters.
Return a JWT on success. Return 400 with field-specific errors on failure.
Log every attempt to a file named auth.log.
```

I paste that into the chat window of my AI coding assistant (I use Cursor for inline edits and GitHub Copilot for autocomplete, but any IDE-integrated LLM works). The spec becomes the system prompt equivalent for that session.

## 2. Generate the skeleton, then fill it by hand

I ask the AI to produce the file structure and imports, but I write the business logic myself.

For a Node.js route, the AI might generate this:

```javascript
router.post('/login', async (req, res) => {
  const { email, password } = req.body;
  // validation and auth logic here
});
```

I keep the skeleton, then I replace the comment with actual validation logic using a library I trust. This step takes me about ten minutes instead of thirty, because I am not staring at a blank file wondering where to put the `req.body` destructuring.

## 3. Use AI for boilerplate, not architecture

AI is strongest at repetitive, well-defined code. I use it for:

- Data transfer objects and type definitions
- Unit test scaffolding
- CSS utility classes
- SQL migration templates

I do not use it to choose a database, design an authentication flow, or split a monolith into services. Those decisions still require context about traffic patterns, team size, and long-term maintenance that a chat window does not have.

## 4. Review every line as if you wrote it

AI-generated code looks correct at a glance. It often imports a module that does not exist, uses a deprecated method, or handles errors inconsistently.

My review checklist:

- Are all imported packages actually installed?
- Is error handling consistent with the rest of the codebase?
- Does this introduce a security issue, such as logging passwords or exposing stack traces?
- Are variable names consistent with our naming convention?

This review adds time. A task that takes twenty minutes to generate can take forty minutes to verify. I accept that trade-off because shipping buggy code costs more than the time I save.

## 5. Refactor with context, not just completion

When I need to refactor an existing file, I paste the whole file into the chat, not just the function I am changing. I ask the AI to explain what it sees before suggesting changes. If the AI misses a side effect, I know its context window is too small for this codebase, and I fall back to manual edits.

For example, I once asked an AI to extract a validation helper from a 300-line service file. It suggested a new function, but it dropped the error logging that happened inside the original block. I caught it during review and restored the logging. Without that check, I would have shipped silent failures.

## The honest limitation

AI writes code faster than I can review it. That means I spend more time auditing than I save in drafting. On some days, the net time savings are
