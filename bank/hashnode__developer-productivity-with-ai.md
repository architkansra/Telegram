# Developer productivity with AI

# How I Ship Code Faster with AI Without Losing Context

I once spent an entire afternoon refactoring a legacy authentication module by hand. I renamed variables, traced callback chains, and rewrote error handling across four files. When I finished, I realized I had introduced a subtle bug in the token refresh logic because I missed one call site. That day taught me that speed without context is just technical debt at a faster pace.

I use AI as a pair programmer, not a replacement. Here is the system I rely on.

## Start with context, not code

Before I ask an AI to write anything, I paste the relevant files into the chat. I include the interface definition, the existing implementation, and one failing test. I ask the model to explain the code back to me in plain English. If its summary misses a business rule I know exists, I know I need to give it more context before accepting any suggestion.

Tools I use: GitHub Copilot for inline completions, Cursor for multi-file refactors, and a local LLM for proprietary code I cannot send to a cloud API.

## Write tests first, let AI suggest implementations

I write the test case myself. Then I prompt: "Make this test pass using the existing patterns in this repository." The AI usually suggests an implementation. I review it line by line. If it looks correct, I run the test suite. If it fails, I paste the error message back and ask for a fix. I rarely accept the first suggestion without modification.

## Use AI for boilerplate, not architecture

I let AI generate the boring parts: DTOs, validation schemas, repetitive CRUD endpoints, and unit tests for happy paths. I do not let it design system boundaries or choose database schemas. Those decisions require context about traffic patterns, team ownership, and future roadmap that no chat window can hold.

Concrete example: I needed a pagination wrapper for a GraphQL API. I wrote the resolver signature and the input type myself. I asked the AI to generate the TypeScript interfaces and the resolver stub.

## One honest limitation

AI excels at pattern matching within a single file, but it struggles with cross-repository consistency. If I change an interface in one service, the AI will not automatically update every consumer unless I explicitly feed it those files. I treat AI output as a draft that requires my review, not as a finished pull request.
