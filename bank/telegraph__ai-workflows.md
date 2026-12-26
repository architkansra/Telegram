# AI workflows

# How I Actually Use AI in My Daily Work (And Where It Still Fails Me)

I have been running a small content and consulting practice for years, and I have tried most of the AI tools that get recommended in threads and newsletters. Most of them I uninstalled within a week. What survived is a fairly narrow set of workflows that save me real hours, and I want to write them down honestly because the honest version is more useful than another listicle of prompts.

## The one workflow that stuck: turning rough notes into a first draft

I take a lot of messy notes. Meeting transcripts, voice memos transcribed poorly, bullet points I scribbled during a train ride. The blank page is not my problem. The problem is that I have raw material in five different shapes and no time to shape it.

My current workflow takes about 45 minutes and produces a draft I can actually edit, instead of the three hours it used to take.

Step one: I dump everything into a single text file. Transcripts, bullets, half-finished paragraphs. No formatting. I paste in any links or facts I want preserved.

Step two: I prompt a model with something very specific. Not "write me an article." Instead: "Here are rough notes. Identify the three strongest claims. For each, find the supporting detail in the notes. Then write a 900-word draft in my voice. Keep the tone conversational and slightly skeptical. Flag any place where you are guessing or inventing a fact." That last instruction matters more than people realize. Models hallucinate less when you explicitly tell them to flag uncertainty, though they still do it.

Step three: I read the draft once without editing. Then I edit it with a red pen, literally on paper, because I catch different errors on paper than on screen. The draft usually needs about 40 percent rewritten. That sounds like a lot, but 40 percent of a 900-word draft is faster than 100 percent of a blank page.

Step four: I verify every fact, quote, and number against my original notes. This is non-negotiable and it is where most people get burned. I have caught models quietly changing a client's revenue figure, swapping a statistic from one industry to another, and inventing a quote that sounded plausible. The draft is a starting material, not a source.

## The second workflow: research compression

I read a lot of industry reports. They run 40 to 80 pages and I need maybe six useful facts from each. I feed the PDF into a model with this prompt: "Extract every specific number, date, and named entity. Group them by theme. For each group, write one sentence summarizing the finding and cite the page number." Then I check the page numbers myself, because models misattribute pages regularly.

This saves me roughly 90 minutes per report. Over a month that is meaningful.

## The tooling, honestly

I use two models, not one. I draft in one and fact-check in another, because they tend to make different errors. When both agree on something, I trust it more. When they disagree, I go to the source. That cross-checking habit has caught more mistakes than any single tool.

For transcription I use a dedicated service rather than a general model, because specialized transcription handles accents and technical terms better. The output is messier to read but more accurate, and accuracy matters more than polish at that stage.

I do not use AI for final editing. I tried it. It smooths out voice in a way that makes everything sound like the same competent but forgettable person. My clients hire me for a specific voice, and a model will happily sand that down to nothing.

## The limitation I cannot get around

Here is the honest part. AI workflows fail hardest on judgment. A model can draft, compress, summarize, and reformat. It cannot tell me whether a client's strategy is wrong. It cannot tell me that a paragraph is technically correct but boring. It cannot tell me that the real story in a dataset is the outlier I almost skipped. That work is still mine, and no prompt I have found moves it meaningfully.

The second limitation is subtler. The more I use these tools, the more my first drafts sound like the tools. I have to actively unlearn certain phrasings. If I am not careful, my writing drifts toward a generic professional register that I would never have chosen. I now keep a file of phrases I catch myself overusing and search for them before I publish.

## What I would tell someone starting out

Pick one repetitive task that you do weekly and automate just that. Do not try to rebuild your whole workflow. Measure the time honestly, including the verification time, because the verification time is real and most people forget to count it. Expect the first month to be slower than doing it by hand. The payoff comes after you have tuned the prompts and learned the failure modes, which takes about four to six weeks of consistent use.

And keep a file of every hallucination you catch. Reviewing it monthly is the fastest way I know to learn where a model is unreliable for your specific domain.
