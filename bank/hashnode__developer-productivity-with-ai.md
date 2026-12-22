# Developer productivity with AI

# AI Didn't Replace My Coding—It Changed Where I Spend My Time

I used to spend entire mornings writing the same boilerplate: validation schemas, API error handlers, repetitive test cases. The code wasn't hard, but it was slow. I would copy-paste from old projects, rename variables, and hope I didn't miss a field. That changed when I stopped treating AI as a code generator and started treating it as a junior pair programmer who needs constant supervision.

Here is the workflow I use, with the exact steps and numbers I track.

## Step 1: Feed it context before asking for code

I never ask an AI to write a feature in isolation. I open the relevant files in my editor first—usually the component, the service layer, and one existing test file—then I paste a short prompt describing what I want.

Example prompt structure I reuse:

> Add a `validateShippingAddress` function to `src/lib/validation.ts`. It must require name, street, city, postal code, and country. Postal code must accept 5-digit US or 6-character Canadian formats. Return Zod schema. Follow existing error message style in this file.

By pointing to the existing file, the AI matches naming conventions and error formats instead of inventing its own. Without this step, I spend twice as long cleaning up the output.

## Step 2: Accept suggestions line by line, never block by block

My IDE shows inline autocomplete. When a suggestion appears, I read it before accepting. I reject about 60 percent of inline proposals. The ones I keep are usually 3 to 10 lines long—enough to save typing, not enough to hide bugs.

I never accept a 50-line block in one keystroke. If the AI generates a large chunk, I paste it into a scratch file, review it function by function, and move only the parts I can explain out loud.

## Step 3: Use the chat interface for architecture, not syntax

For syntax questions, inline autocomplete is faster. For architecture, I switch to a separate chat window. I ask questions like:

- Where should this validation live: the route handler or the service layer?
- What is a clean way to handle partial updates for this resource?
- Name three edge cases for this date-range picker.

The chat is useful for exploring options, but I make the final decision. I treat the AI's answer as a starting point, not a specification.

## Step 4: Write the tests myself, use AI for edge cases

I write the happy-path test first. Then I ask the AI to suggest edge cases:

> I have a function that calculates tax based on state and order total. Suggest five invalid inputs and two boundary conditions.

The AI might list negative totals, missing state codes, and tax-exempt customers. I take the list and write the actual test assertions myself. This catches gaps in my thinking without letting the AI write tests that pass for the wrong reasons.

A task that used to take me four hours—building a form with validation, API integration, and tests—now takes about forty-five minutes of drafting plus twenty minutes of review. The time saved goes into reviewing logic, not into writing more features.

## The honest limitation

AI writes code that looks correct but fails under conditions I do not anticipate. It will suggest a library function that is deprecated, an import path that does not exist, or a security pattern that leaks data in a specific configuration. I have caught AI-generated code that handled authentication tokens correctly in the happy path but stored them in local state where any browser extension could read them.

Because of this, I spend more time reviewing than I used to. The trade-off is real: I draft faster, but I cannot ship without reading every AI-suggested line as if I wrote it myself. If I stop reviewing, the velocity gain disappears into debugging time.

## What stays human
