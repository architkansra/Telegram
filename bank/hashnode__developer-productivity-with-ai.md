# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I stopped writing boilerplate by hand. Not because I stopped caring about code quality, but because the first draft of a repository, a controller, or a test file is rarely where the interesting problems live. I use AI to compress that first draft so I can spend my actual attention on edge cases, performance, and the parts of the system that only I understand.

Here is the workflow I run on almost every feature.

## The loop I actually use

1. **Write the interface first.** I define the types, function signatures, or API contracts manually. If I don't know what the code should do, AI cannot figure it out for me.
2. **Generate the implementation.** I feed the interface to the AI assistant and ask for a first pass. I accept what matches my mental model and reject the rest.
3. **Write the tests before I run the code.** I prompt the assistant to generate test cases for the happy path and two failure modes I care about.
4. **Run, observe, correct.** I execute the tests. If something fails, I paste the error message back into the chat with the relevant file context and ask for a fix.
5. **Refactor by hand.** Once the tests pass, I read the AI-generated code line by line. I rename variables, extract methods, and remove anything I do not understand. Code I cannot explain in code review is code I do not merge.

## Specific tools in my stack

- **GitHub Copilot** for inline completions while I type. It handles imports, repetitive property assignments, and standard library boilerplate.
- **Cursor** for multi-file refactors. I use it when I need to rename a concept across ten files or convert a callback-based module to async/await.
- **Claude** for architecture decisions. I paste a rough description of a module and ask for three different structural approaches with trade-offs.
- **A local regex tester** combined with AI-generated patterns. I never trust AI-generated regular expressions until I test them against real input strings.

## A real example: building an API endpoint

I needed a POST endpoint that accepted a JSON payload, validated it against a schema, wrote to a database, and returned a 201 with the created resource.

Without AI, I would spend roughly 40 minutes writing the route handler, the validation middleware, the database query, and the response serializer. With my loop, I wrote the TypeScript interface in five minutes, generated the handler in two minutes, and spent twelve minutes fixing a mismatch between the schema field names and the database column names. Total time: under twenty minutes. The time I saved went into writing tests for invalid payloads and a race condition in the write path.

## The honest trade-off

AI writes code that looks correct but fails silently in edge cases. It will confidently suggest a deprecated method, a wrong API argument, or a database query that works on small datasets but locks the table under load. I treat every suggestion as a draft, not a merge-ready pull request. The trade-off is that I spend less time typing and more time reading and reviewing code I did not write myself. If I skip the review step, I ship bugs faster than I could write them by hand.

## What I will not use it for

I do not ask AI to design authentication logic, encryption routines, or anything touching user data privacy. Those areas require exact knowledge of the threat model and the regulatory environment, neither of which an assistant can see from my codebase.

If you adopt this workflow, start with one file type you write constantly—test files, controllers, or CSS components—and automate only that. Expand the loop once the assistant's suggestions match your team's style guide more often than they miss it.
