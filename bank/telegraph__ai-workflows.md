# AI workflows

# Building AI Workflows That Actually Save Time

I spent six months trying to automate my content pipeline before I realized I was solving the wrong problem. The breakthrough wasn't better prompts or fancier tools—it was accepting that AI works best as a collaborator, not a replacement.

## The Setup That Stuck

My current workflow runs on three tools: Obsidian for capture, a local Llama 3 70B instance via Ollama for drafting, and a single Python script that handles the formatting pipeline. Total monthly cost: $0 in API fees, about $40 in electricity for the 3090 running inference.

Here's the actual sequence:

**Capture (2 minutes)** — Voice memo into Obsidian on my phone while walking the dog. No structure, just raw thoughts. The voice-to-text is messy but complete.

**Structure (5 minutes)** — I paste the transcript into a template with four sections: Problem, Constraint, Approach, Open Questions. The template forces me to separate what I know from what I'm guessing.

**Draft (15 minutes)** — Local model expands each section. I use a system prompt that says: "Write like a practitioner who's made expensive mistakes. Include specific numbers. Flag uncertainty explicitly." The model hallucinates less when I give it permission to say "I'm not sure about this part."

**Edit (20 minutes)** — This is where the time goes. I rewrite the draft's voice, cut the hedging language the model loves, and insert the specific tool versions, error messages, and recovery steps that only come from doing the work.

**Format (automated)** — The Python script converts my markdown to HTML, generates the RSS item, creates the social variants, and pushes to the static site generator. Zero decisions here.

## Where the Time Actually Goes

The editing phase consumes 50% of total time. I tried rushing it. Published three pieces that felt "AI-written" in the worst way—competent but forgettable. Readers noticed. Comments dropped 60% on those posts.

The limitation I won't sugarcoat: **this workflow doesn't scale to breaking news or high-volume output.** I publish two deep pieces a month. If you need daily posts, you'll need API-based pipelines, human editors, or both. The local model approach caps at my GPU's throughput and my editing bandwidth.

## What Changed My Output Quality

Three specific adjustments:

1. **Stopped asking for "comprehensive" outputs.** Now I prompt for "one worked example with the exact command that failed and how I fixed it." The model stops inventing plausible-sounding nonsense.

2. **Built a personal style corpus.** I fed the model 50,000 words of my previous writing—not to clone my voice, but to teach it my sentence rhythms and vocabulary range. The difference is subtle but real.

3. **Added a "verification pass" prompt.** After the draft, I run: "List every factual claim, tool version, and number in this piece. Mark each as verified, uncertain, or fabricated." Catches about 40% of hallucinations before I see them.

## The Honest Trade-off

Running local models means I'm always one driver update away from broken inference. Two weeks ago, an NVIDIA update broke Ollama's CUDA detection. Lost a morning debugging instead of writing. Cloud APIs don't have this problem—they have cost and privacy problems instead. Pick your poison.

The workflow isn't elegant. It's held together by a cron job, a temperamental GPU, and my willingness to rewrite mediocre drafts. But it produces work I'd put my name on. That's the only metric that matters.
