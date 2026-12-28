# AI workflows

# The AI Workflow I Use to Automate Online Earnings

I built an AI workflow to handle the repetitive parts of my online earning system. It does not write everything for me, but it removes the blank-page problem and cuts production time by roughly 75 percent. Here is exactly how it is put together, what tools I use, and where it still falls short.

## The workflow in five steps

**Step 1: Capture the topic**  
I keep a Google Sheet with three columns: target keyword, product name, and affiliate program. When I add a row, a Make.com scenario watches that sheet and triggers the rest of the chain. I usually load ten to fifteen rows at the start of a month.

**Step 2: Research the product**  
The scenario sends the product name to Perplexity through its API with a prompt that asks for five verifiable facts: price, warranty terms, main specifications, common complaints, and where to buy. Perplexity returns citations, which I keep in a separate tab for later verification.

**Step 3: Draft the article**  
The research output goes into an OpenAI assistant with a custom prompt. I ask for an 800- to 1,000-word article structured as a buying guide: introduction, three comparison criteria, a short pros-and-cons list, and a conclusion with a call to action. The prompt specifies a tone that is direct and helpful, not hype-driven. Output is usually around 900 words.

**Step 4: Format for publishing**  
A second LLM pass converts the draft into HTML suitable for WordPress. It adds H2 tags, writes a meta description under 160 characters, and inserts placeholder image alt text. Make.com then pushes the result to WordPress as a draft post.

**Step 5: Human review and publish**  
I open the draft, read it aloud once, check the affiliate link, and hit publish. This review takes me eight to twelve minutes per article.

## Numbers I track

- Articles produced per month: 12  
- Average editing time per article: 10 minutes  
- API cost per article: approximately $0.40 to $0.70  
- Total monthly tool cost: under $25  
- Time saved compared to writing from scratch: about 2.5 hours per piece

## The honest limitation

The AI occasionally invents product specifications or confuses two similar model numbers. I never publish without checking the manufacturer’s website for price and key features. That verification step is non-negotiable, and it is the main reason the workflow remains semi-automated rather than fully hands-off.

If you are building something similar, start with one product category you already know well. It is much easier to spot AI hallucinations when you are familiar with the subject matter.
