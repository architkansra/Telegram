# Developer productivity with AI

# How I Cut My Debugging Time in Half Using AI Without Letting It Write My Code

I've been writing software for about eight years, mostly backend work in Python and Go. When AI coding assistants started getting genuinely useful, I did what most developers do: I tried to use them for everything. That lasted about two weeks before I realized I was spending more time reviewing generated code than I had saved.

The shift happened when I stopped treating AI as a junior developer and started treating it as a rubber duck that can read stack traces. My debugging time dropped significantly, and more importantly, my code quality stayed where it was before. Here's the exact workflow I settled on.

## The Rule I Follow Now

AI never writes code that ships. Period.

That sounds extreme, but it's the rule that made everything else work. I use AI for three things: understanding errors, explaining unfamiliar code, and generating throwaway scripts I'll delete in ten minutes. The moment I let it write a function that stays in my codebase, I found myself spending longer in review than I would have spent writing it myself.

This isn't a moral stance. It's a time calculation. When I generate a 40-line function, I need to verify every branch, every edge case, every variable name. When I write it myself, I already understand the constraints. The cognitive load is different.

## The Three Uses That Actually Save Time

### Reading Stack Traces at 2 AM

This is the biggest win. I paste a full stack trace into my AI tool of choice along with the relevant file, and I ask one specific question: "Which line in this trace is the actual origin of the failure, and why?"

Not "fix this." Not "explain this error." Just origin and cause.

I've found that AI is genuinely good at tracing through exception chains and identifying where a value first became wrong. A trace that might take me twenty minutes to unwind manually gets unwound in about thirty seconds. The catch is I still verify it myself. I've had cases where the AI confidently pointed at the wrong line because it misunderstood variable shadowing. So I treat its answer as a hypothesis, not a conclusion.

### Explaining Code I Didn't Write

When I'm onboarding onto a new service or reviewing a PR from someone else, I paste functions into the chat and ask for a plain-English summary. This saves me from reading 200 lines of unfamiliar code and then still not being sure I understood the side effects.

The useful part isn't the summary itself. It's the follow-up questions. "What happens if this database call returns None?" "Is there a race condition between these two calls?" The AI will sometimes catch things I missed, and even when it's wrong, the act of forcing it to reason through edge cases makes me think harder about the code.

### Throwaway Scripts

I write a lot of one-off scripts: data migration dry-runs, log parsing, quick API probes. These are code that I will run once and delete. AI is perfect here because the verification cost is near zero. If the script is wrong, I see it immediately and ask it to fix the specific issue.

I keep a template for these. I give the AI the exact input format, the exact desired output, and one example. Vague prompts produce vague scripts. Specific prompts produce scripts that work on the first try about seventy percent of the time.

## The Tools I Actually Use

I keep it simple. I use Claude through its web interface for deep debugging sessions because I can paste long traces and have a back-and-forth conversation. I use GitHub Copilot inline for autocomplete, but I treat every suggestion like a draft I didn't ask for. I accept maybe one in ten suggestions, and I read all ten before deciding.

I've tried a few of the all-in-one IDE agents, and for my workflow they add more friction than they remove. The context switching between watching the agent work and doing my own thinking broke my flow state. Your mileage may vary, especially if you're doing more greenfield work than maintenance work.

## The Honest Trade-Off

Here's what nobody talks about: using AI this way has made me slower at reading code in some situations.

When I rely on AI to explain unfamiliar code, I'm not building the muscle of reading it myself. I've noticed on days when the AI tool is down or slow, I feel more friction getting into an unfamiliar codebase than I did a year ago. It's a real skill atrophy, and I don't have a clean answer for it.

My current mitigation is a "no AI Friday" rule. One day a week, I debug and review everything manually. It's painful. It's also the only thing keeping my reading skills sharp. I'd recommend some version of this to anyone who uses AI heavily.

## The Takeaway

The developers who get the most out of AI aren't the ones who generate the most code with it. They're the ones who use it to reduce time spent on things that aren't actually software engineering: reading logs, parsing unfamiliar code, writing throwaway tooling. The actual engineering still happens in your head. AI just clears the path so you can get there faster.

If you take one thing from this: next time you hit a wall, paste the full trace into an AI, ask it where the failure originated, verify that answer yourself, and see how much time you save. Then decide if the approach fits your work.
