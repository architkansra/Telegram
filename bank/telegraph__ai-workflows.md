# AI workflows

# The Three-Stage AI Workflow I Actually Use Every Day

I have wasted more hours on AI tools than I care to admit. Not because the tools are bad, but because I kept treating them like magic answer machines instead of like very fast, very confident interns who need supervision. What finally worked was stopping the hunt for one perfect tool and instead building a small pipeline where each tool does one job and then gets out of the way.

Here is the workflow I run on almost every substantial piece of writing, research, or analysis I produce. It has three stages: gather, draft, verify. Each stage uses a different model and a different prompt shape, and the whole thing takes roughly ninety minutes for a project that used to take me half a day.

## Stage one: gather with a research tool

I start in a tool built for retrieval, not generation. Perplexity is my usual first stop, though anything that cites sources works. The prompt I use is almost always the same shape: "Find me the three to five strongest sources on X, with one-sentence summaries of what each argues, and flag where they disagree."

Two things matter here. First, I cap the number at five sources. More than that and I am not researching, I am hoarding. Second, I explicitly ask where sources disagree, because that disagreement is usually where the interesting angle lives. If everything agrees, the topic is settled and probably boring to write about.

I paste the output into a plain text document and read it myself. This is the step most people skip. I do not let the model summarize the summaries. I read the actual snippets it returns and click through to at least two of the original sources. Twenty minutes spent here saves an hour of hallucinated detail later.

## Stage two: draft with a strong reasoning model

For drafting I switch to a different model. I use Claude for this, mostly because I have found it follows structural instructions more reliably than others I have tried. The prompt is a contract, not a wish. I give it the research notes, the audience, the length, the tone, and the outline as a numbered list.

A concrete example of the instruction I send:

"Using the notes below, write a first draft of roughly 1,200 words aimed at practitioners, not beginners. Tone: direct, no hype. Follow this outline exactly: 1) the problem, 2) why common fixes fail, 3) the method, 4) one honest limitation, 5) takeaway. Do not invent statistics. If you need a number and the notes do not contain one, write [NEED SOURCE] in brackets instead."

That last instruction is the most important line in the whole workflow. It converts hallucination from an invisible failure into a visible marker I can chase down later. I have never had a model ignore it entirely, and even when it slips, the brackets make the slip easy to spot.

The draft comes back in about thirty seconds and is never publishable. That is fine. It is scaffolding, not a finished wall.

## Stage three: verify with a fresh model

This is the step that separates a workflow from a party trick. I take the draft and feed it to a third model, usually GPT-4-class, with a completely different prompt: "You are an editor who has never seen this topic. List every factual claim in this text that you cannot verify from general knowledge. For each, say whether it sounds plausible, suspicious, or clearly wrong. Do not rewrite anything."

I do not ask it to fix the text. Fixing is my job. I only want a second set of eyes flagging claims. The overlap between what this model flags and what I already suspected is usually high, and occasionally it catches something I would have missed.

Then I do the actual verification myself: check the bracketed gaps, confirm the quotes, and re-read for voice. The model drafts; I own the output.

## The honest limitation

The trade-off is speed versus surprise. This pipeline is fast for the kind of work where I already know the shape of the answer and just need help producing and stress-testing it. It is slow and often counterproductive for genuinely exploratory work, where the act of writing is the thinking. When I am trying to figure out what I believe about something, the first draft should come from my own hands, because the friction of writing is where the ideas form. I have ruined essays by letting a model produce a fluent first version that sounded right but was built on assumptions I had never examined.

So the rule I follow: if the goal is to communicate something I already understand, use the pipeline. If the goal is to understand something I do not yet, close the chat window and open a blank document.

That single distinction has saved me more bad work than any prompt trick I have ever learned.
