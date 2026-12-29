# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I treat AI as a junior pair programmer who types fast but needs constant supervision. It writes code, explains logic, and catches obvious mistakes, but it does not understand my system the way I do. My job is to decide what to build and verify that what it generates actually works.

My setup has three parts: an IDE with inline AI completion, a separate chat window for architecture questions, and a terminal for running whatever the AI suggests. I do not switch between them constantly. I open the chat when I am stuck, and I use inline completion when I know what I want but do not want to type every character.

Here is how I use it in practice.

## Reading unfamiliar code

When I open a function I did not write, I select the whole block—usually 150 to 250 lines—and ask the AI to explain what it does, where the side effects are, and which edge cases it handles. It returns a bulleted summary in seconds. Without that, I would spend 15 to 20 minutes tracing variables through nested conditionals.

I never accept the summary at face value. I check each claim against the actual source. The AI saves me time on the initial read, but I still do the verification myself.

## Writing tests

I describe the behavior I want in plain language. For example: "Given a user with an expired subscription, when they call the export endpoint, then return a 403." The AI generates a test file with mocks and assertions. I usually delete or rewrite about half of it, but having a first draft cuts my test-writing
