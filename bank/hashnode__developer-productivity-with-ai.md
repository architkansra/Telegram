# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control  

*Published December 19, 2026 | 6-minute read*

I used to spend mornings staring at a blank test file, typing the same imports and mock setups over and over. Today I start with a concise prompt and finish with a quick review. AI has reshaped my daily output, but it has not shifted my responsibility for what finally ships.

## Delegating Boilerplate, Not Architecture  

When I need a new API endpoint, I do **not** ask the tool to “build a payment service.” Instead I ask it to generate the request validation, the response serializer, and the unit-test stubs. I still sketch the data flow, name the domain events, and decide where transactions begin and end. The model handles the repetitive typing; I handle the decisions that break production.  

In my experience, splitting the work this way means I spend far less time on scaffolding without giving up control over architecture. The AI writes the boilerplate; I decide where it fits. This approach aligns with what Google Research recently demonstrated with its *Model Specializer* system—rapid prototyping that slashes setup time, but the study emphasized that human direction remains the critical differentiator between a working prototype and maintainable code.

## A Consistent Prompt Style (Not a Rigid Template)  

I keep my prompts short and focused so the output is predictable, but I avoid a rigid, checklist-style template. A typical prompt looks like this:

> Write a TypeScript function that takes an array of user objects and returns a map of user ID to email address. Skip users without an email. Return an empty map for empty input. Include JSDoc. Do not use external libraries.

The prompt supplies just enough context, constraints, and a concrete example for the model to produce code I can paste into a scratch file, run against my example, and either accept or discard within minutes. I’ve found that targeted prompts like this work better than vague instructions, but I adjust the wording every time rather than copying and pasting the same block.  

This practice finds a parallel in Anthropic’s work on *Rattle*, a domain-specific language designed to make model interactions more predictable and less prone to “prompt drift.” While I don’t use Rattle directly, the principle is the same: structure the interaction so the model’s strengths are maximized and its guesswork minimized.

## The Review Step Is Non-Negotiable  

I never merge AI-generated code into a feature branch without reading every line. My rule: if I cannot explain a line to a teammate during a code review, I delete it and write it myself.  

Instead of a bullet-point checklist, I ask myself three questions that cover the most common failure modes:

1. Does the code handle the null case the way my database expects?  
2. Are the variable names consistent with the surrounding module?  
3. Did the tool import a library we do not use or embed a hard-coded secret?  

This disciplined review loop directly echoes findings from OpenAI’s *Staying in the Loop* research, which measured human oversight in agent-mediated workflows. Their data showed that the most productive teams didn’t reduce human involvement—they restructured it. The human stays “in the loop” not as a bottleneck, but as the final quality gate. For simple functions, reviewing the output takes about as long as writing it from scratch. For repetitive tasks—data transformers, form validators, similar CRUD endpoints—I still save time because the structural scaffolding is already in place and I’m only verifying and adapting it.

## Measured Time Savings  

Across a typical week I track three categories of work:

- **Boilerplate and tests** – a task that once required ~40 minutes of manual typing now takes about 10 minutes total: a few minutes to generate and review, then a quick sanity check.  
- **Regex and SQL** – a query that previously demanded 20 minutes of documentation reading is now tuned in about 5 minutes, with the model suggesting patterns I verify and adapt.  
- **Architecture and design decisions** – unchanged. These remain firmly in the human domain, and I’ve found that’s where the real value lies.

Across a week of mixed work, I see a net time reduction of roughly 25–30 percent on the tasks I’ve delegated. More importantly, the quality burden has shifted: I catch fewer “silly” mistakes in production, and I have more mental bandwidth to focus on the problems that actually matter.

## The Bigger Picture  

I’m under no illusion that AI is a silver bullet. Reuters’ recent insight found that young people fear AI is taking their jobs, and the evidence suggests those fears are warranted in some sectors. At the same time, leading AI researchers have recently stepped forward with warnings about unchecked deployment—some calling for slower, more deliberate progress.  

My approach isn’t about racing ahead; it’s about staying in the loop, keeping the human in the driver’s seat, and using AI where it adds real value without surrendering responsibility. If you try the pattern I’ve described here, I’d encourage you to measure your own time savings, but also measure your own peace of mind. The goal isn’t to do more—it’s to do work that matters, better.

---

*If you found this useful, consider subscribing for more hands-on takes on developer tools and AI-aided workflows.*
