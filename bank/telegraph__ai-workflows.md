# AI workflows

# The AI Workflow I Actually Use (And Where It Breaks)

I spent a long stretch trying different AI setups before landing on one I stuck with. The version that lasted is boring, which is probably why it lasted.

Here's the shape of it.

I keep a single Notion page called "Inbox." Every idea, half-thought, screenshot, and voice note goes there. Nothing is organized at capture time. Organizing at capture is how I used to lose things.

Once a day, usually late morning, I drag that inbox into a prompt. The prompt is the same every time: "Group these into three buckets: do now, do later, or not worth doing. For 'do now,' write a one-line next action." I use Claude for this. GPT works too; I just got used to Claude's tone.

That single step took my task triage from about 45 minutes to roughly 8. The real saving isn't the time. It's that I stopped dreading the inbox.

For writing, I have a different rhythm. I never ask the model to write the thing. I ask it to argue with me. I dump a rough outline, then prompt: "What's the weakest point here, and what would a skeptic say?" I fix the outline, then write the draft myself in a plain text editor. Only after the draft exists do I bring the model back in for a pass: "Find sentences that are vague or overlong. Don't rewrite them, just point at them."

That pass catches about 15 things per draft. I accept maybe 9. The other 6 are intentional, and I'd rather have the model flag them than silently smooth them over.

For research, I use a two-model check. One model (I use Perplexity for this) pulls sources and quotes. A second model gets the claims with the sources stripped, and has
