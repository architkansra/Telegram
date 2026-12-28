# Developer productivity with AI

# AI-Assisted Development: A Practitioner's Workflow

I’ve always preferred writing code that solves real problems rather than wrestling with scaffolding. A few years back, I hit a point where the ratio of boilerplate to actual logic felt tilted the wrong way. That’s when I started integrating large language models into my day-to-day development rhythm, not as a magic wand, but as a pair programmer that handles the repetitive heavy lifting.

**What I actually use**

I keep the tools narrow and the loop tight. In my editor, I have a code-completion assistant that understands the context of the file I’m editing, not just the symbol under the cursor. When I’m setting up a new service, I’ll type a one-line function signature and accept the implementation suggestion, then review it line by line. For refactoring, I select a block of code and ask the model to “extract this into a pure function with these inputs and outputs.” The key is that I’m always the one signing off on the change.

For testing, I’ll paste a function and request “generate 3 unit tests that cover the happy path and one edge case.” I don’t copy-paste blindly; I read each test, run it, and adjust the assertions if the model missed a boundary condition. This alone has cut my test-writing time by roughly 40 percent, without sacrificing coverage.

**A concrete daily rhythm**

1. **Skeleton first** – I write the function name and type annotations myself. Then I invoke the completion assistant to fill the body. I accept only what makes sense in the surrounding context.
2. **Logic check** – If the generated code involves algorithmic steps, I trace through the logic manually or with a quick debugger run before moving on.
3. **Test generation** – I ask the model for tests, run them, and fix any mismatches. This becomes part of the commit, not an afterthought.
4. **Documentation** – I’ll request a short JSDoc or docstring block, review it for accuracy, and push it alongside the code.

The whole loop takes maybe 15 minutes longer than writing everything from scratch the first few times, but the accumulated savings over weeks of work are noticeable. I’m writing less boilerplate, and I’m staying in the flow state longer because I’m not constantly switching contexts to handle mechanical tasks.

**The honest trade-off**

The limitation I’ve found is that the model’s suggestions are only as good as the context I give it. If I’m working on a large, unfamiliar codebase with lots of implicit conventions, the assistant can produce code that looks plausible but doesn’t fit the project’s patterns. I’ve had to rewrite entire functions because the model missed a project-specific utility function that everything else relies on.

To counter this, I keep a short “context file” in my repo that lists the most-used types, common error-handling patterns, and project-specific conventions. I’ll paste a snippet from that file when I start a new task. It’s a small upfront investment, but it keeps the model’s output aligned with how I actually write code.

**The bigger picture**

AI-assisted development isn’t about offloading thinking. It’s about offloading the parts of coding that don’t require deep creative decision-making. When I use it as a filter for boilerplate, a generator for test skeletons, and a refactoring pair, the time I save adds up without compromising the parts of the job that matter most: understanding the problem, designing the solution, and maintaining the code over time.
