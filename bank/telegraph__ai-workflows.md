# AI workflows

# Building a Repeatable AI Workflow for Telegraph Articles

I used to write every Telegraph article by hand, one at a time, until I missed a deadline because I got stuck on the third paragraph. That was the moment I stopped treating AI as a chatbot and started treating it as a production line. I now run a fixed workflow that turns a blank page into a publish-ready draft without guessing what to do next.

The system has five steps, and I run them in the same order every time.

**Step 1: Intake log**
I keep a simple spreadsheet with four columns: topic, target word count, primary keyword, and publication status. I never start a draft without filling all four fields. If the topic cell is empty, I do not open the AI tool. This keeps me from wasting tokens on vague requests.

**Step 2: Research capture**
Before I write a prompt, I gather three source links and paste them into a notes file. I look for a statistic, a quote, and a counter-argument. I write a one-sentence summary of each source in my own words. This takes ten minutes, but it prevents the AI from inventing facts.

**Step 3: Prompt template**
I use a saved prompt template with four parts: role, context, constraints, and output format. A typical version looks like this:

- Role: You are an experienced Telegraph feature writer.
- Context: Write an article about [topic] for a general audience.
- Constraints: Keep it under 900 words. Use short paragraphs. Do not use bullet points. Include the phrase [primary keyword] in the first paragraph and the conclusion.
- Output format: Return only the article body. No intro from you. No meta-commentary.

I set the temperature to 0.7 and the maximum output to 1,200 tokens. I run the prompt once and save the raw output in a separate file before I touch it.

**Step 4: Human edit pass**
I read the draft aloud and mark three places where the logic jumps. I replace at least two AI-generated transitions with my own sentences. I add one specific example from my own experience—usually a number or a named tool I have actually used. I check the keyword placement and cut any sentence that does not move the argument forward. This edit pass takes about twenty minutes per article.

**Step 5: Publish and archive**
I copy the final text into the publishing platform, set the status column in my spreadsheet to Done, and move the raw AI output to an archive folder. I do not publish the raw output. I also do not delete the archive; I keep every version for at least six months in case I need to show how a piece changed.

The honest trade-off is speed versus voice. The AI handles structure and first drafts quickly, but the articles still sound like AI until I spend time rewriting the opening and closing paragraphs. I save hours on research and outlining, but I cannot fully automate the part that makes a reader feel like a real person wrote it. If I skip that edit, the piece gets published, but it does not perform well.

I run this workflow in blocks of twenty articles. It is not magic, but it is repeatable, and repeatability is what keeps the output moving when motivation runs low.
