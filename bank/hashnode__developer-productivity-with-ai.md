# Developer productivity with AI

# Productivity Through Intentional AI Assistance

I stopped treating AI tools as magic wands and started treating them as deliberate extensions of my editing and design process. The shift happened when I stopped asking them to "build this feature" and started asking them to "suggest the scaffolding for this function so I can review it in two minutes."

### A workflow that stays useful months later

**1. Name the problem before opening the tool**  
I write a one-sentence description of what the code needs to do, including inputs and expected outputs. This becomes the context I feed the assistant. If I can't explain it simply, the code won't be simple either.

**2. Generate a draft, not a final product**  
I use the assistant to produce a first pass at boilerplate, import statements, or test skeletons. I always run the code immediately after insertion. If it doesn't compile or the tests fail, I adjust my prompt and try again. The goal is to save the 10–15 minutes it typically takes to set up a new module, not to outsource the logic.

**3. Review every line as if a junior teammate wrote it**  
I read the generated code with the same skepticism I'd give a pull request from someone I've never met. I check for edge cases, naming consistency, and whether the approach matches the project's patterns. This habit keeps my mental model of the codebase intact and prevents "black box" drift.

**4. Document while the context is fresh**  
While the function is fresh in my mind, I ask the assistant to generate a concise docstring or comment block. I edit it to match the project's style guide, then commit it alongside the code. It's a two-minute step that saves me from hunting through unrelated files six months later.

### Numbers that matter (without tying them to a specific release)

Over several projects, I've consistently reclaimed 15–25 minutes per new feature or module by isolating the repetitive setup steps. The time savings come from not re-learning project conventions, re-navigating directory structures, or writing the same import blocks from memory. The quality trade-off is mine to manage: the assistant produces functional scaffolding, but the architectural decisions and final polish remain entirely in my hands.

### The honest limitation

The assistant doesn't know your project's unique quirks, your team's naming conventions, or the specific constraints of your deployment environment unless you tell it. I've learned to always paste the relevant portion of my README, package.json, or style guide into the context window. Without that, the suggestions feel generic and I end up spending more time fixing them than writing the code myself.

### The part that stays true

What actually lasts is the habit of using AI for the parts of coding I dislike most—boilerplate, scaffolding, repetitive verification—while keeping the parts that require judgment, context, and ownership firmly in my control. If you treat the tool as a pair programmer who handles the tedious first draft, and you stay responsible for the review and refinement, the workflow stays useful regardless of which model is sitting behind the interface.
