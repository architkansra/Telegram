# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I stopped fighting autocomplete and started treating AI as a pair programmer who never gets tired. My output did not magically double, but the boring parts of my job shrunk enough that I can focus on architecture instead of syntax.

## My daily toolset

I use three tools in rotation, and none of them are a magic button.

*   **GitHub Copilot** inside VS Code for inline suggestions while I type.
*   **Cursor** for refactoring across multiple files at once.
*   **Claude** or **ChatGPT** for explaining legacy code and writing test cases from scratch.

## The workflow I follow

Every morning, I open a ticket and follow the same sequence.

**Step 1: Write a failing test first.**  
I define what success looks like before asking AI to write anything. This keeps me from accepting code that compiles but does not solve the problem.

**Step 2: Ask AI to implement the function.**  
I paste the test into the chat and ask for the implementation that makes it pass. I specify the language, framework version, and any internal libraries I am required to use.

**Step 3: Review every line.**  
I never copy-paste AI output directly into a feature branch. I read it, run it, and adjust variable names to match my codebase conventions.

**Step 4: Generate commit messages and PR descriptions.**  
Once the tests pass, I feed the diff to the AI and ask for a conventional commit message and a summary of changes. This saves me five to ten minutes per ticket.

**Step 5: Ask for an edge-case review.**  
Before opening the pull request, I paste my diff into the chat and ask what I might have missed. I usually get two or three valid points, such as missing null checks or unhandled error states.

## A concrete example

Last month I had to convert a nested JSON API response into TypeScript interfaces. Doing it by hand would have taken twenty to thirty minutes of clicking through documentation and typing field names.

I pasted a sample response into the chat, asked for Zod schemas and matching interfaces, and received them in seconds. Two fields were marked optional when they should have been required, and one type was too broad. Fixing those took five minutes. Total time: eight minutes instead of twenty-five.

## What the numbers look like

*   **Boilerplate for a new feature module:** dropped from roughly forty minutes to about five minutes.
*   **Unit test coverage:** I write three times more tests now because generating the skeleton takes seconds instead of twenty minutes.
*   **Debugging:** AI helps me spot null pointer risks or unhandled promise rejections in two minutes that might otherwise take me fifteen minutes of reading stack traces.

## The honest limitation

AI writes code that looks correct but sometimes references deprecated APIs or imports packages that do not exist in my lockfile. I have merged hallucinated dependencies twice. The trade-off is speed versus vigilance: I save time writing, but I must spend equal time auditing every suggestion before it reaches production.

## Bottom line

AI will not replace judgment. It replaces typing. The developers who benefit most are the ones who treat every suggestion as a draft, not a final answer.
