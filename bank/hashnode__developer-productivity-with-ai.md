# Developer productivity with AI

# How I Use AI to Cut Feature Work From Three Days to One and a Half

I used to treat AI coding assistants like autocomplete with better marketing. The turning point came when I stopped asking for complete features and started asking for small, verifiable pieces.

## The workflow I actually use

For a typical medium feature, I break the work into five steps:

1. Write the contract first: types, route signatures, database fields, and expected errors.
2. Ask AI for a skeleton only, not the implementation.
3. Implement one function at a time.
4. Generate tests after the code exists, then force the tests to expose gaps.
5. Refactor in a separate prompt, with a strict size limit.

On a recent CRUD-style feature, that looked like this: I wrote roughly 45 lines of types and route signatures, asked for a 130-line skeleton, filled in business logic function by function, then generated 28 tests. The final pull request stayed under 250 changed lines.

## The tools and when I use each

I do not use one assistant for everything.

- GitHub Copilot in VS Code: inline completions for repetitive boilerplate, such as DTOs, mappers, and simple controllers.
- Cursor chat: multi-file edits where the change touches routes, services, and tests together.
- Claude: architecture trade-offs, naming, and turning vague requirements into concrete interfaces.
- ChatGPT: regex, SQL queries, and one-off shell commands.

The split matters because each tool is better at a different shape of task. Inline completion is fast but narrow. Chat is slower but can reason across files. A design discussion needs a model that can hold the whole system in context.

## Prompts that work better than “build this feature”

Vague prompts produce code that looks finished and is not. I now use prompts like this:

```text
Here is the existing UserService.
Add a method deactivateAccount(accountId: string): Promise<void>.
Rules:
- Return only the method body.
- Use the existing repository pattern.
- Throw Account
