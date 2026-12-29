# Developer productivity with AI

# How I Use AI to Ship Code Faster (Without Losing Control)

I used to spend the first hour of every feature sprint writing the same boilerplate: controller routes, data transfer objects, and basic validation rules. It was necessary work, but it rarely required deep thinking. Now I hand that first draft to an AI pair programmer, review the output, and move straight to the logic that actually matters.

## My daily workflow with AI coding tools

I treat AI as a junior developer who types quickly but needs constant supervision. Here is the exact loop I follow:

1. **Scaffold the endpoint.** I paste my database schema into the chat window and ask for a route handler, request validation, and a response serializer. I specify the language and framework so the output matches my project structure.
2. **Generate the test skeleton.** I ask for five unit tests covering the happy path, missing fields, invalid types, server errors, and edge cases. I do not copy-paste these blindly; I use them as a checklist for what I still need to verify manually.
3. **Review in the IDE.** I paste the generated code into my editor, run the linter, and execute the test suite. If something fails, I paste the error message back into the chat and ask for a fix.
4. **Refactor for readability.** AI tends to nest conditionals three levels deep. I flatten the logic, rename variables to match my team's conventions, and remove unused imports before committing.

This process turns a task that used to take me forty minutes into a fifteen-minute review. I still write every line of business logic myself, but I no longer type the same `try/catch` block ten times a week.

## Explaining unfamiliar codebases

When I inherit a legacy service, I paste a 300-line function into the AI and ask it to explain what each block does, where the side effects are, and which variables control the flow. I ask it to draw a mental model in plain language, not to rewrite the code. This helps me spot the risky sections before I touch them.

I verify its explanation by tracing one execution path through the debugger. If the AI says a variable is always initialized, I check the constructor. If it says an API call is idempotent, I read the integration documentation. The AI gives me a starting map; I still walk the terrain.

## Debugging with error messages

When a production error appears in my logs, I copy the stack trace and the surrounding function into the chat. I ask for three possible causes, ordered from most likely to least likely. I then test each hypothesis in my local environment.

The AI is good at spotting common mistakes: off-by-one errors, missing null checks, and incorrect HTTP status codes. It is less reliable at diagnosing race conditions or issues that depend on specific infrastructure state. I use it to generate hypotheses, not to confirm root causes.

## Writing documentation and commit messages

I feed the AI a diff and ask it to write a pull request description that explains the *why*, not just the *what*. I also ask it to draft a README section for a new module, including setup instructions and an example call. I edit everything before publishing. AI-generated documentation tends to be generic; my job is to add the context that only someone who actually ran the code would know.

## The honest trade-off

There is one cost I have noticed: the more I accept AI-generated code without fully tracing through it, the slower I become at debugging that same code six months later. When I write a function line by line, I build a mental model of its edge cases. When I review and accept a generated block, I often understand the happy path but miss the failure modes. I now make myself rewrite at least one critical path by hand in every feature, even if the AI version works, just to force that mental model into place.

##
