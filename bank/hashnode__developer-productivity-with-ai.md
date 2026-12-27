# Developer productivity with AI

# How I Actually Use AI to Stop Drowning in Boilerplate

I used to spend forty percent of my day writing the same five functions over and over. `fetch` wrappers, error handlers, type definitions for API responses—it was tedious, it was error-prone, and it was boring. Then I started treating AI not as a magic wand, but as a junior developer who reads documentation incredibly fast but forgets context easily.

Here is the exact workflow I use to keep my coding speed high without letting my code quality slip.

### 1. The "Context-First" Prompt Strategy

The biggest mistake developers make is asking AI to write a function in a vacuum. AI doesn’t know your project’s specific folder structure, your preferred error-handling library, or your naming conventions unless you tell it.

My process starts with a single, comprehensive prompt. I don’t just say, "Write a React component for a user profile." I paste the relevant interfaces, the existing utility functions, and the styling approach (e.g., Tailwind vs. CSS Modules) into the context window first.

*   **Step 1:** Copy the relevant TypeScript interfaces or type definitions from my codebase.
*   **Step 2:** Paste them into the AI chat with a clear instruction: "Use these types exactly as defined. Do not create new types unless necessary."
*   **Step 3:** Describe the component’s behavior, not just its look. "This component needs to handle optimistic UI updates. If the API fails, show a toast notification using our existing `useToast` hook."

This reduces the number of iterations from five to one. I get code that actually fits my project architecture.

### 2. Generating Tests Before Implementation

I’ve found that writing tests *after* the code is written often leads to patchy coverage. Instead, I use AI to generate the test cases first.

I provide the function signature and a few edge cases I want to cover (e.g., "null input," "network timeout," "invalid data format"). The AI generates the Jest or Vitest test suite. I then review the tests to ensure they match my business logic expectations. Once I’m happy with the tests, I ask the AI to write the implementation that passes those specific tests.

This "Test-Driven AI" approach ensures that the code I accept is actually tested for the scenarios I care about, rather than just the ones the AI thought of.

### 3. Refactoring with Specific Constraints

AI is excellent at refactoring, but only if you give it constraints. A generic "clean up this code" prompt often results in over-engineered solutions that are hard to maintain.

When I hand off a messy function for refactoring, I specify:
*   **Complexity limit:** "Keep the cyclomatic complexity under 5."
*   **Dependency limit:** "Do not introduce new npm packages."
*   **Style guide:** "Use functional composition over class-based inheritance."

This forces the AI to make disciplined decisions rather than creative ones, which is exactly what I want for production code.

### The Honest Trade-Off: The "Hallucination" Trap

The biggest downside to this workflow is the false sense of security. AI is confident. It will confidently invent a method that doesn’t exist or use a library version that isn’t installed in your project.

I never paste AI-generated code directly into production. I always run it through my linter and, crucially, I read it line by line. If I see a method call I don’t recognize, I verify it. If I see a complex logic block, I trace it manually. The AI is a drafter, not the editor. If you stop reading, you start shipping bugs.

### Tools I Use Daily

*   **Cursor:** This is my primary editor. It has AI built into the IDE, so I can ask it to "explain this file" or "find all usages of this function" without leaving my coding environment. It feels like having a pair programmer who never gets tired.
*   **GitHub Copilot:** I use this for inline suggestions while I’m typing. It’s great for boilerplate, like generating a standard CRUD operation or a utility function.
*   **Postman with AI:** When dealing with complex APIs, I use Postman’s AI assistant to generate the request payloads and validate the responses. It saves me from manually constructing JSON bodies.

### Final Thought

AI doesn’t replace developers; it replaces the part of development that is repetitive. By offloading the boilerplate and the initial drafting to AI, I can focus on the architecture, the edge cases, and the user experience. The key is to stay in the loop. Don’t let the AI drive; let it navigate while you hold the wheel.
