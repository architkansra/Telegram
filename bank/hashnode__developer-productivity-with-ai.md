# Developer productivity with AI

The AI suggested a clean split into three modules, and I reviewed each one. The whole thing took about 20 minutes of my time, plus 5 minutes of back-and-forth to match the existing style. That’s roughly a 40% reduction in time compared to doing it entirely by hand.

I also keep a short “prompt library” in a markdown file. When I’m switching contexts—say, moving from a Python service to a Node endpoint—I pull up a few saved prompts that ask the model to output code in my preferred style, with specific imports and error-handling patterns. It’s not about delegating the thinking, but about reducing the friction of typing out the same structures repeatedly.

*One honest trade-off:* AI can produce code that looks correct at first glance but subtly mismatches the project’s conventions or introduces edge-case bugs. I’ve learned to treat the output as a first draft that I review with the same care I’d give a junior teammate’s pull request. The speed gain is real, but it comes with a review overhead that I factor into my estimation.

*What stays constant:* The most productive habit I’ve formed is using AI for the “middle” of a task—the boilerplate, the scaffolding, the repetitive logic—while keeping the start (problem definition, requirements) and end (testing, polishing, decision-making) firmly in my hands. That balance lets me move faster without losing the architectural awareness that only comes from writing and reasoning through the code myself.

If you’re curious about trying this, I’d suggest picking one recurring task you do weekly and instrumenting it: time the task, add an AI step, time it again, and compare. The numbers will tell you whether the trade-off works for your workflow, and the habit of measuring will outlast any specific tool.
