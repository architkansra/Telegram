# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend mornings staring at a blank test file, waiting for the right test cases to occur to me. Now I start with a failing test and an AI pair programmer. The difference is not that I write less code. It is that I spend less time on boilerplate and more time on decisions that actually matter.

Here is the workflow I have settled on, with the numbers I actually see.

## 1. Feed the AI context, not just instructions

I do not paste a one-line request like "write a login function." I open the relevant source file, copy the surrounding code, and paste it into the chat alongside the prompt.

Example prompt structure I reuse:

```
Here is the existing user service:
[code block]

Write a unit test for the updateEmail method. Use Jest. Mock the database layer. Cover the case where the email is already taken.
```

Because the model sees the actual imports, naming conventions, and error patterns in my codebase, the first suggestion usually compiles. Without that context, I spend ten minutes fixing import paths and mock signatures.

## 2. Generate tests before implementation

When I add a new feature, I ask the AI to write the tests first. I paste the interface or API contract, then request test cases for the happy path, validation errors, and server failures.

I run the tests. They fail. Then I ask the AI to implement the feature until the tests pass. This loop takes
