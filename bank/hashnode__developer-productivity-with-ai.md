# Developer productivity with AI

# AI in My Daily Developer Workflow

I used to spend hours writing the same boilerplate: controller files, database migrations, unit test skeletons, and README sections. Now I start most tasks by describing the goal to an AI assistant and editing its output instead of typing from a blank file.

Here is how I use AI across my development cycle, the tools I reach for, and where it still falls short.

## Scaffolding new features

When I begin a new feature, I give the assistant three things: the tech stack, an example of an existing similar feature in my codebase, and a one-paragraph description of what I need.

For example, if I am adding a webhook endpoint in a Python FastAPI project, I paste an existing endpoint and say:

> "Create a new POST /webhook/stripe handler that validates the signature, inserts the event into PostgreSQL using SQLAlchemy, and enqueues a background task. Follow the error-handling pattern in the attached file."

The assistant returns a route file, a service module, and a test stub. I review it, adjust the SQLAlchemy model imports to match my project, and run the test suite. Writing this from scratch used to take me twenty to thirty minutes. With AI, it takes two to five minutes of prompting and editing.

I keep a snippet library of my most common prompts so I do not rewrite them every time. One prompt handles React component scaffolding with TypeScript and Tailwind. Another handles Dockerfile generation for a Go service. Reusing these keeps the output consistent with my team's style.

## Reading legacy code

Joining an existing project means reading code written by someone else months ago. I copy a single function or class into a chat window and ask the assistant to explain it in plain language, including side effects and edge cases.

I find this most useful for:

- Regular expressions buried in validation logic
- Database queries with multiple joins
- State management slices in a frontend application

Instead of interrupting a teammate, I get a first-pass understanding in seconds. I treat the explanation as a hypothesis, not documentation. I verify it by running the code with a debugger or writing a small test that exercises the path I am curious about.

## Debugging stack traces

When an error appears in production, I paste the full stack trace and the surrounding source code into the assistant. I ask it to list the most likely causes and suggest a fix.

It often spots things I missed: a null pointer on a specific line, a mismatched type in a function argument, or a missing environment variable. I do not apply the suggestion blindly. I reproduce the error locally first, then apply the fix and confirm the test passes.

This works best when I include context: the operating system, the language version, and the dependency versions I am using. Without that, the assistant tends to guess based on the most common version of a library, which may not match mine.

## Writing tests

I write the implementation first, then ask the assistant to generate unit tests for it. I paste the function and say:

> "Write pytest cases for this function. Cover the happy path, an empty input, a malformed input, and a network timeout."

The assistant usually produces ten to fifteen test cases. I keep the ones that make sense, delete duplicates, and add assertions for business rules the assistant could not know about.

For integration tests, I ask it to generate the test data fixtures and the setup/teardown logic. This is where I save the most time, because fixture boilerplate is repetitive and easy to get wrong.

## Commit messages and documentation

After a feature is done, I paste the diff into the assistant and ask for a conventional commit message and a short changelog entry. I edit the output to match my repository's conventions before committing.

For internal documentation, I use AI to draft the "how to run this service"
