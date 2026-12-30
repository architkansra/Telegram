# AI workflows

# The AI Workflow That Actually Survived My Business: Three Months of Iteration, One Honest Trade-Off

I spent the better part of a quarter rebuilding how I work around AI, and most of it failed. Not in dramatic ways. In the quiet, expensive way that matters more: I'd finish a task and realise I'd spent longer checking the output than doing it by hand. So this piece is about the one workflow that stuck, the numbers behind it, and the trade-off I still haven't solved.

The surviving setup is unglamorous. I use four tools: Claude for drafting and reasoning, Perplexity for sourced research, Zapier for routing, and Notion as the single place everything lands. Nothing exotic. The value comes from the order of operations, not the software.

Here's the workflow, with the time each stage takes me.

**Stage 1: Brief capture (four minutes).** Every task starts in Notion with a template I built: objective, audience, length, three things the piece must contain, one thing it must not. I fill this in before touching any AI tool. This single step cut my revision cycles in half, because the model is no longer guessing what I want. I used to skip this. I don't anymore.

**Stage 2: Research (twelve minutes).** I run the brief through Perplexity with a specific instruction: return five sources, each with one quotable fact, and flag any claim that appears in only one place. I read the sources. Not summaries of sources. The actual pages. This is the stage most people skip, and it's where the hallucination risk lives. In a sample of forty pieces I checked against primary sources last month, Perplexity's initial summary contained one material error in six of them. Six in forty. That's 15 per cent. Unacceptable for anything published under my name, so I verify manually. Always.

**Stage 3: First draft (eight minutes).** The verified notes go into Claude with the brief attached. I ask for a structure first, not prose. Once I approve the outline, I ask for the draft section by section. Never the whole thing at once. Whole-thing drafts come back smooth and forgettable. Section-by-section drafts keep the argument's spine intact, and I can reject a weak section without losing the rest.

**Stage 4: My pass (twenty minutes).** This is where the voice lives. I read aloud. Anything that sounds like a press release gets rewritten. I add the specific numbers, the named tools, the small failures. AI is very good at confident generality. Readers are very good at noticing it.

**Stage 5: Routing (two minutes).** Zapier moves the finished piece from Notion to my publishing queue and logs the time spent in a spreadsheet. That log is the most valuable part of the whole system. After three months I have 187 logged tasks, which is enough data to be honest about what's actually working.

The numbers, because they're the point. Average task time before this workflow: 94 minutes. After: 46 minutes. That's a 51 per cent reduction. But the breakdown matters more than the headline. Research and drafting compressed dramatically. My own editing pass barely moved: 22 minutes before, 20 now. The lesson I drew from that is uncomfortable. AI didn't make me faster at thinking. It made me faster at the mechanical parts around thinking, which freed up time I then had to spend on judgment I was already spending. Net gain was real but smaller than the marketing suggests.

The trade-off I promised you, and the one I haven't solved: consistency. The workflow produces reliable output on familiar tasks, where the brief is clear and the sources are strong. On novel tasks, or tasks where the sources conflict, the whole thing slows down and I'm essentially back to manual work with extra steps. I've tried to fix this with more elaborate prompting. It hasn't worked. The honest answer is that some tasks are just hard, and AI doesn't flatten that curve the way I hoped it would.

One more thing, because it's the detail I'd want if I were reading this. I keep a failure file. Every output I reject goes into a Notion database tagged with why: wrong tone, hallucinated stat, buried lede, missed nuance. Forty-three entries so far. The patterns are predictable. Tone failures cluster on opinion pieces. Stat failures cluster on anything involving money. Nuance failures cluster on anything involving regulation. Knowing where the model reliably stumbles is worth more than any prompt template I've written.

If you build one thing from this, build the brief template. Four minutes. Measurable difference. Everything else is refinement.

The workflow won't make you prolific. It'll make you faster at being yourself, which is a smaller and more honest claim.
