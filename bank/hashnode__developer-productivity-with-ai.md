# Developer productivity with AI

# Developer Productivity with AI: A Timeless Workflow

I stopped treating AI as a magic button and started treating it as a pair programmer who speaks a specific language. The shift happened when I stopped asking it to "write a function" and started structuring requests around clear inputs, expected outputs, and constraints I could verify.

### The workflow I actually use

**1. Prompt templates for repeatable tasks**  
I keep a small set of prompt patterns in a text file. When I need to generate a SQL migration, a React component skeleton, or a Python utility, I fill in the blanks. The prompts include: the language, the problem domain, edge cases to consider, and a "do not do" list. This cuts my setup time for routine code from several minutes to under a minute, and the output is consistent enough that I rarely need to start from a blank file.

**2. Inline completion inside the editor**  
I use the inline completion feature built into my editor (it works with multiple models, not just one brand). I accept suggestions sparingly—usually when the pattern is obvious and I can verify the logic in under ten seconds. The real productivity gain isn't that it writes code for me; it's that it keeps my train of thought moving without me having to switch contexts to search documentation or copy-paste from previous projects.

**3. Test scaffolding**  
When I have a new function or module, I ask the model to generate a set of unit test cases based on the function's signature and documented behavior. I then run the tests, watch them fail, and iterate. This pattern alone has helped me maintain higher test coverage on side projects without the usual friction of writing tests after the fact.

**4. Refactoring assistance**  
I’ll paste a block of code I’ve already written and ask the model to suggest improvements, rename variables for clarity, or convert a synchronous function to async. I treat the output as a set of suggestions, not a final commit. I run the test suite after every change, and if something breaks, I revert and rephrase the request.

### One honest limitation

AI is excellent at surface-level code generation, but it doesn't understand your system's architecture. I’ve had it suggest patterns that look correct locally but conflict with global error handling or database constraints. The trade-off is that I spend extra time reviewing and mentally integrating the generated code into the larger picture. If I’m not careful, I end up with "working" code that’s fragile in production because the AI didn't see the full context.

### The takeaway

Productivity isn't about how much code the model writes for you. It's about reducing the friction between having an idea and having working code you can trust. The most effective approach I've found is to use AI for the predictable, repetitive parts of development—boilerplate, test skeletons, routine transformations—and keep the creative, architectural, and high-stakes decisions firmly in my hands.
