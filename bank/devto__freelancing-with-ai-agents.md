# Freelancing with AI agents

# Freelancing with AI Agents: A Workflow That Holds Up

My first real test with an AI agent came when a client needed a functional prototype of a contact-form-to-email script within a tight turnaround. I hadn’t worked with autonomous agents before, so I set up a simple environment, fed the agent a clear brief, and let it generate the initial code. What followed wasn’t magic—it was a cycle of review, refinement, and testing that I’ve repeated dozens of times since.

**The setup I use stays largely the same**

I start by writing a short project brief in a markdown file. It includes the problem statement, expected inputs/outputs, and any constraints (tech stack, security requirements, etc.). I’ve found that the clearer the brief, the less back-and-forth the agent needs. Once the brief is ready, I paste it into the agent interface along with any relevant context—repository links, API docs, design files—and ask for a first draft.

**What I actually do with the output**

The agent usually returns a working starting point: a Python script, a Node.js endpoint, a CSS component. I don’t copy-paste blindly. Instead, I run the code, check the logs, and note where it falls short. If the agent missed an edge case—I once had it forget to validate email format on the server side—I add a comment or a test case and ask it to fix that specific piece. This “generate, test, iterate” loop typically takes me three to five cycles to reach a version I’m confident shipping.

**How I price and communicate**

I charge per project rather than hourly for AI-augmented work, because the speed boost is real but the quality-control time is uneven. I tell clients upfront that I’m using an AI agent to accelerate the initial build, and that the final deliverable will be reviewed, tested, and fine-tuned by me. Most appreciate the transparency and the faster delivery time. I usually quote a base rate that reflects the reduced development time, and I’ll add a small adjustment if the scope expands significantly.

**One honest limitation I’ve hit**

The agent’s context window means I can’t dump a massive legacy codebase into a single prompt and expect a clean refactor. I keep projects modular: each agent session handles a single component or function, and I merge the results myself. It’s an extra step, but it keeps the output reliable and makes debugging much simpler.

**What I’d tell someone starting out**

Pick one agent interface and stick with it long enough to learn its quirks. Learn how to structure prompts so the agent returns exactly what you need—be specific about language, framework, and error handling. Treat the first output as a draft, not a final product. The real value isn’t that the agent writes code; it’s that you can go from a blank file to a testable prototype in a fraction of the time it used to take, leaving more energy for the parts that actually require human judgment: architecture, user experience, and edge-case handling.

If you’re already freelancing and looking to integrate AI agents, start with a small, well-defined task. Build the brief, run the loop, and see how much time you save. The workflow scales, but it starts with a single, clear prompt and a willingness to treat the output as a collaboration, not a replacement.
