# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend hours writing the same boilerplate: repository interfaces, DTO mappings, and basic unit tests that assert nothing interesting. I integrated AI into my editor and cut that overhead roughly in half. The catch is that I had to change how I read code, not just how I write it.

## My stack

I run three tools side by side:

- **GitHub Copilot** inside VS Code for inline completions.
- **Cursor** for multi-file refactors and chat-driven edits.
- **Claude** through a browser tab for architecture questions and regex patterns I always forget.

I do not use AI to generate entire features from a one-sentence prompt. I use it to remove typing fatigue while I keep full authorship of the logic.

## The workflow

### 1. Start with a failing test

Before I ask AI for anything, I write one failing test that defines the expected behavior. If the test is red, I know exactly what the code must do. If I skip this step, AI tends to produce generic implementations that pass a smoke check but miss edge cases.

Example:

```typescript
it('should return empty array when no orders match the filter', () => {
  const result = service.findByStatus('archived', []);
  expect(result).toEqual([]);
});
```

### 2. Paste context, not just instructions

When I open the chat panel, I paste the surrounding interface, the error message, and the relevant model definition. AI writes better code when it sees the actual types in my project instead of guessing them.

Bad prompt:

> Write a function to validate user input.

Better prompt:

> Here is the `UserRegistrationDto` interface and the `ValidationError` class. Add a method that checks email format and password strength, throwing `ValidationError` with field-specific messages.

### 3. Review the diff line by line

I accept suggestions only after I can explain every block to myself. If Copilot suggests a three-line helper I do not understand, I reject it and write the helper manually. Unreviewed AI code becomes technical debt the moment it is merged.

### 4. Ask for tests after implementation

Once the feature works, I ask the AI to generate additional test cases for boundary conditions: empty inputs, null values, concurrent calls, invalid enum strings. I keep the tests that pass and delete the ones that test nothing meaningful.

## A concrete example

I needed to paginate a list of audit logs sorted by timestamp. Instead of writing the offset logic by hand, I described the entity fields and asked Cursor to generate the repository method. It produced a working implementation in seconds, but it used `skip` and `take` in the wrong order for our database driver. I caught it because I had already written the integration test. The fix took two minutes; without the test, it would have reached production as a silent data issue.

## The honest limitation

AI writes plausible code that compiles but does not match my team’s conventions or domain rules. It will import a library that is not in our lockfile, or use a deprecated API because its training data includes older versions. I spend as much time verifying imports and checking documentation as I save in typing. The productivity gain is real, but it comes from faster drafting, not from skipping review.

## What I keep in mind

AI is a pair programmer that never gets tired, but it also never owns the system. I treat every suggestion as a draft from a junior developer who knows syntax but not our production environment. The goal is not to write more code; it is to ship correct code with less repetitive effort.
