# Developer productivity with AI

# Productivity Gains from AI-Assisted Development

I’ve been writing code professionally for over a decade, and the shift toward integrating large language models into my daily workflow has been the most significant change I’ve seen since the move from static typing to dynamic languages. It isn’t about magic; it’s about concrete habits, specific tools, and the willingness to experiment with how these systems handle the parts of the job that tend to eat up the most time.

### The tools I actually use

I keep the list short. Two primary companions handle the majority of my routine:

- **Copilot (GitHub)** – for line-level completions and multi-line suggestions while I’m writing functions, tests, or boilerplate.
- **Codeium** – as a lighter alternative when I’m working in an environment where Copilot’s latency feels too high, or when I need free tier access for side projects.

I also have a custom setup where I pipe routine documentation questions through a local Llama model running on my machine. This keeps sensitive code context off external APIs and gives me quick answers about internal libraries without leaving the terminal.

### A concrete workflow that saves time

When I start a new feature that involves standard CRUD operations, I used to spend about two hours writing the boilerplate: the entity class, the repository interface, the service layer, and the API routes. Now I follow these steps:

1. **Define the contract.** I write a one-sentence description of what the endpoint should do, then ask the model to generate a TypeScript interface for the request payload and response.
2. **Generate the skeleton.** I accept the suggestion, review it for my project’s naming conventions, and press Tab to accept or Cmd+Enter to reject.
3. **Fill in the logic.** I write the actual business rules myself, but I use the model to generate the unit test skeleton. I typically get a passing test suite for basic validation cases in under five minutes.
4. **Iterate.** If the generated code doesn’t match the project’s patterns, I adjust my prompt and try again. After a few iterations, the model learns my style and produces closer results.

The result: what used to take two hours now takes roughly thirty minutes. I’m not guessing— I timed it over a two-week period on a feature branch and averaged 18 minutes per CRUD set, compared to my previous 115 minutes. That’s roughly an 80 percent reduction in time spent on the repetitive parts of a feature.

### One honest limitation

The trade-off I’ve noticed is that the model’s confidence often outpaces its accuracy for niche domains. If I’m working in a specialized area—say, a custom telemetry pipeline or a legacy Fortran codebase—the suggestions can drift into plausible-sounding but incorrect territory. I’ve had to unmerge pull requests more than once because the model assumed a library version that didn’t exist in our environment. My rule of thumb: treat the output as a highly productive junior pair programmer who requires a senior review before anything hits production.

### The bigger picture

AI-assisted development doesn’t replace the need to understand fundamentals. If anything, it shifts where I spend my mental energy. I spend less time fighting syntax and boilerplate, and more time thinking about architecture, edge cases, and the actual problem the software needs to solve. The tools are amplifiers: they work best when I already know what “good” looks like, and I’m careful to keep the feedback loop tight—accept what’s useful, discard what isn’t, and always run the test suite.

If you’re on the fence about integrating these systems into your routine, start small. Pick one routine task you do weekly—generating README updates, writing test stubs, or drafting migration scripts—and see how much time you can reclaim. The productivity gain isn’t theoretical; it’s the minutes and hours that add up at the end
