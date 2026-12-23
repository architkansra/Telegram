# AI workflows

# My AI Workflow for Turning Research Into Published Drafts

I used to spend four hours gathering sources before writing a single paragraph. Now the same process takes about forty minutes, and I do it with a chain of tools I connected myself. It does not write the piece for me, but it removes the blank-page problem.

Here is the exact workflow I run.

## Step 1: Capture research in Perplexity

I start with a focused query in Perplexity and tell it to return five sources maximum. I copy each URL into a Notion database with three properties: Source, Key Claim, and Confidence. If a source looks weak, I flag it and move on. This keeps my research pool small enough to verify later but large enough to avoid tunnel vision.

## Step 2: Export source text

Once I have five sources, I copy the relevant passages into a plain text file. I strip out ads, navigation bars, and cookie notices. The file usually runs between 1,500 and 2,000 words. I label each passage with the source name so the next step knows where a claim came from.

## Step 3: Generate an outline and draft

I feed that text file into the OpenAI API using GPT-4 with a prompt that asks for two things: a six-point outline and an 800-word first draft based only on the provided sources. I set temperature to 0.3 so the model stays close to the material. The output lands in my clipboard within seconds.

## Step 4: Paste into Google Docs and verify

I paste the draft into Google Docs. Then I open each of the five source tabs and check every statistic, quote, and proper noun against the original. This takes about twenty minutes. If the AI misattributes a claim or invents a number, I delete or rewrite that sentence before moving on.

## Step 5: Publish

After verification, I move the cleaned draft into my content management system, add headers, and schedule it. The whole pipeline—from research query to scheduled post—fits inside one morning.

## The honest limitation

The model sometimes hallucinates page numbers or mixes up which source said what. I never publish without opening the original source and verifying every statistic by hand. That verification step is non-negotiable, and it is the part no amount of automation can remove.
