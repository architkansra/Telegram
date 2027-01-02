# AI workflows

# Sustainable AI Workflows for Independent Practitioners

I’ve been running AI-assisted content and analysis work for years, and the biggest lesson I’ve learned is that consistency beats hype. I’m not talking about “the latest prompt trick” that disappears in a month—I’m talking about a repeatable structure that lets me go from a rough idea to a finished piece without constantly second-guessing the output.

**The core of my workflow is a three-phase loop: capture, structure, verify.**

*Capture.* I start by dumping whatever I’m working with—a topic, a set of notes, a client brief—into a plain-text file or a note-taking app. I don’t bother with fancy formats here; plain text is searchable, portable, and won’t break when the next tool update lands. I usually aim for 300–500 words of raw material. That’s enough to get a sense of the subject without overwhelming the context window.

*Structure.* Before I touch any model, I map the output I need. I use a simple role-context-output template that I’ve refined over time. For example, I’ll frame the prompt like this: “You are a subject-matter expert in [field]. Based on the following source material, summarize the key points into [specific format, e.g., a bullet-list of actionable takeaways].” I keep the role explicit, the context attached, and the desired format concrete. This alone cuts my editing time by roughly 40% compared to vague, open-ended prompts.

*Verify.* I never trust the first pass. I run the output through a quick check against my original material, looking for three things: factual alignment, tone match, and any hallucinated citations. If something feels off, I iterate on the prompt’s formatting rather than rewriting the whole thing. This step usually takes about 10–15 minutes for a 800-word piece.

**One honest trade-off.** The rigor of this loop means I can’t always move at breakneck speed. When a project needs to be done in under an hour, I skip the full verify step and accept a higher revision rate later. It’s a speed-versus-quality lever I pull depending on the deadline, and I’m upfront about which mode I’m in with anyone I’m collaborating with.

**Tools that stay useful.** I keep a lightweight Python script handy that strips formatting from copied text and injects it into my prompt template. I use VS Code’s multi-cursor to tweak prompt variations in bulk. For API calls, I stick with the official Python client for the model I’m using—it’s not the “newest” wrapper, but it’s reliable and doesn’t require me to rewire my code every time the platform shifts. I also keep a running spreadsheet of prompt versions, success rates, and the time each took to iterate. It’s not glamorous, but it’s what lets me look back six months from now and see what actually moved the needle.

The thing about evergreen workflows is that they’re not about mastering the current interface. They’re about building a practice that survives interface changes, model updates, and shifting deadlines. If you’re starting out, I’d recommend picking one part of the loop—structure or verification—and locking that down before adding the next. The rest follows.
