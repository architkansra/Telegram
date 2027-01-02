# AI workflows

# How I Run a Two-Person Content Operation on Three AI Workflows

I run a small content shop with one part-time editor and myself. Two people, roughly forty pieces a month across blogs, newsletters, and social posts. The only reason that output is sane is that I stopped treating AI as a chatbot and started treating it as three distinct workflows with fixed inputs and outputs. Everything below is the setup I actually use, named tools included, with the one trade-off that still bites me.

## Workflow one: the outline engine

Every piece starts with a brief I write by hand. Topic, audience, one argument, three supporting points, and the action I want the reader to take. That brief goes into Claude with a system prompt that says: "Return only a numbered outline. No prose. No intro. No headings beyond the outline itself." I get back eight to twelve numbered points in about ten seconds.

I then spend two minutes reordering them. The AI is fast at generating structure but bad at prioritising what matters most to my specific reader, so I move the strongest point to position two and the weakest to the end or cut it. The outline becomes the document I write against.

The gain here is not speed of writing. It is speed of deciding what to write. I used to stare at a blank document for twenty minutes. Now I have a skeleton in under three.

## Workflow two: the draft extender

I write the opening paragraph myself, every time, by hand. It sets voice and tone and I do not trust a model with that. Once that paragraph exists, I paste it plus the outline into a second prompt that asks for a full draft in the same voice, section by section, roughly two hundred words per section.

I use a temperature of 0.6. Lower and it reads like a manual. Higher and it starts inventing anecdotes I never told it. At 0.6 it stays close to my phrasing but fills in connective tissue I would otherwise type out by hand.

The draft comes back at about eighty percent. The remaining twenty percent is mine: I rewrite every claim that contains a number, I add one concrete example per section from my own experience, and I delete any sentence that starts with "In today's fast-paced world" or "It's important to note that." Those two phrases appear in roughly half of all outputs and they are dead weight.

## Workflow three: the repurpose machine

One long piece becomes five short ones. I feed the finished article into a third prompt that outputs a newsletter intro, three social posts, and a short summary. Each output gets a fixed character limit in the prompt. Newsletter intro: one hundred words. Social posts: two hundred eighty characters each, three distinct angles. Summary: fifty words.

I run these through a simple n8n automation that drops each into a Google Sheet column, and my editor reviews and schedules from there. The automation took me an afternoon to build. It saves about three hours a week of copy-pasting between documents.

## The honest trade-off

Here is what still costs me. The draft extender workflow is fast, but it homogenises my voice over time. When I read six months of my own output back to myself, the sentence rhythm is more uniform than it was before I started using it. The model nudges every paragraph toward the same cadence, and I catch myself accepting its phrasing because it is adequate and adequate is faster than good.

My fix is blunt. Every fifth piece I write entirely by hand, no AI at any stage. Those pieces take twice as long and they are where my voice lives. I treat them as calibration. If the hand-written ones start sounding like the AI-assisted ones, I know I have drifted too far.

That is the system. Three workflows, two people, forty pieces a month, one afternoon of automation, and one deliberate slowdown every fifth article to keep the voice honest.
