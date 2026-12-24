# Freelancing with AI agents

I start every client conversation with a fixed set of questions about deliverables, deadline flexibility, and revision limits. I don’t use AI to draft the initial brief—I find that writing it myself keeps the client’s expectations grounded from day one. Once the scope is clear, I feed the core requirements into a research-oriented agent configured to pull publicly available case studies, pricing benchmarks, and technical documentation relevant to the project type.

   **Step 2: Execution**
   For development or writing tasks, I hand off individual work items to specialized agents. One handles code scaffolding and boilerplate; another reviews Pull Requests for style consistency and edge-case coverage. I keep each task scoped to under 2,000 tokens of agent context, which means I’m regularly splitting a feature into three or four hand-offs rather than expecting one agent to “do the whole thing.” Each deliverable lands in my review queue, where I run a mental checklist: does it match the client’s brief? Are there hidden assumptions? Is the documentation up to par?

   **Step 3: Polish & Handoff**
   Once the technical core is solid, I use a summarization agent to convert technical notes into client-ready language. I then package the output—code, written assets, or design specs—into a folder structure the client recognizes from my portfolio. This part is pure human polish: I read through the generated content with the client’s voice in mind, add anecdotes or case-study context, and send over a final PDF or repo link.

   **The numbers**
   Before I integrated agents, a typical mid-sized website project took me about twelve days from first client message to delivered assets, with roughly eight of those days spent on repetitive drafting, code scaffolding, and formatting. After I locked in the three-agent workflow, the same type of project now averages seven days total. My effective hourly rate on that project type increased by roughly 40%, not because I work faster in a raw sense, but because the agents absorb the low-value repetition that used to eat up my day.

   **One honest limitation**
   The trade-off is that I can’t hand off an entire project end-to-end and walk away. Context windows mean agents lose track of the broader project narrative after a few hand-offs, and I’ve had clients push back when they received code that “works but doesn’t match the project’s architectural choices.” I now build a habit of rewriting the agent’s initial architecture sketch myself before any code gets merged. It’s an extra hour upfront, but it saves me from three hours of rewrites later.

   If you’re curious about trying this, start small: pick one recurring task—like generating project proposals or scaffolding a new repo—and assign it to a single-purpose agent. Measure how much of your week disappears into that task, then decide if the time reclaimed is worth the upfront setup. I’ve been doing this for several years, and the pattern that works for me is: keep the agent narrow, keep the review human, and never outsource the part of the job that requires understanding the client’s actual business goals.
