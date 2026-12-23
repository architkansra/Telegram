# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Trusting It Blindly

I build backend services for a living. My default loop used to be: read ticket, open editor, write code, write tests, debug, review, repeat. AI did not replace that loop. It shaved the dead time out of the middle.

Here is the exact setup that stuck for me.

## The 3-phase workflow

1. **Plan first, prompt second.** I write a 5-line spec in a comment: input, output, constraints, edge cases. Then I ask the assistant to generate the function signature and one happy-path implementation. If the spec is vague, the output is vague.

2. **Generate tests before trusting the code.** I ask for unit tests covering the edge cases I listed. I read them. If a test looks wrong, I fix the spec, not the test.

3. **Diff review with a second pass.** I paste the final diff and ask: "What could break in production?" I ignore generic answers and look for specifics: null inputs, retry loops, auth checks.

## Where it actually saves me time

- Boilerplate: DTOs, mappers, validation schemas. I save roughly 20–30 minutes per endpoint.
- Test scaffolding: first draft of unit cases. I save 15 minutes, then spend 10 reviewing.
- Docs: README snippets and OpenAPI descriptions. I save 10 minutes.

Total on a small feature: about 45 minutes of typing I no longer do.

## Where it costs me time

- **Hallucinated APIs.** The model invents methods that do not exist. I caught a fake Redis lock method once. Fixing that took longer than writing
