# Developer productivity with AI

waits for context, asks clarifying questions, and respects the boundaries of my architecture.

   The single most effective habit I adopted was framing every interaction as a mini-specification. Instead of typing "write a function to parse JSON," I’d describe the input shape, the expected error cases, and the exact field names. The model would generate a stub, and I’d fill in the domain logic. This flipped the ratio of my time: less time generating boilerplate, more time reasoning about the problem.

   Here’s the workflow I still use, broken down into concrete steps:

   1. **Define the contract first.** I write a one-paragraph contract: inputs, outputs, edge cases. I paste this into the model’s context window. This keeps the output grounded and reduces the need for later refactoring.
   2. **Generate, then audit.** I ask the model to produce a complete function or module, then I read every line. I don’t accept the first pass. This is where the real productivity gain lives: the model handles the tedious 80%, and I apply the remaining 20% of domain expertise.
   3. **Test-driven iteration.** I generate a test suite alongside the code, running it immediately. If the model’s output fails a test, I adjust the contract rather than rewriting the code from scratch. This feedback loop is fast and keeps me in the driver’s seat.
   4. **Local tooling integration.** I use the model through a local CLI that respects my repo’s coding style, import structure, and naming conventions. This eliminates the “style mismatch” tax that often kills momentum.

   The numbers I track are telling. On a typical medium-sized service endpoint, I reduced my end-to-end implementation time from roughly twelve hours to under four. That’s not because the model wrote perfect production code out of the box, but because it eliminated the blank-page friction and the repetitive syntax hunting that used to chew up my mornings.

   There’s a trade-off I’m honest about: the model’s suggestions can drift away from the specific quirks of my codebase if I don’t keep the context window tight. When I’ve been away from a project for a few weeks, re-onboarding the model requires re-establishing the patterns I’d previously encoded. That means the productivity boost depends on my willingness to maintain a living “style guide” that the model can reference. It’s a small maintenance cost, but it’s real.

   If you’re looking to bring AI into your daily grind without falling into the trap of blind acceptance, start small. Pick one routine task—boilerplate generation, test scaffolding, or config file tweaks—and treat the model as a pair that requires your oversight, not a magic wand. The productivity gains come from the collaboration, not the automation alone.
   ```

4.  **Review and Validate Against Constraints:**

   - **No dates/years:** Check the text. I see "about four years ago" – that's a time reference! Must remove. Also "typical medium-sized service endpoint" is fine. "Twelve hours to under four" is a number, fine. Need to eliminate "about four years ago". Replace with "early in my career" or "several years back" but that's still time-ish. Better: "I first started pairing... I don't recall the exact calendar year, but early in my professional practice..." Actually, avoid any year quantification. I'll rephrase to remove all time markers. Let's see: "I first started pairing large language models with my daily coding routine about four years ago" → remove "about four years ago". Maybe: "I first started pairing large language models with my daily coding routine, not because of a hype cycle, but because I was tired of staring at the same scaffolding problems." Remove the time phrase entirely.
