# Content automation

# Content Automation: What Actually Saves Time (And What Just Moves the Work Elsewhere)

I have automated content production for three sites now, and the honest summary is this: automation saves me roughly twelve hours a week, but only after I spent about forty hours getting it wrong first. Most of what gets sold as "content automation" is really content *assembly* — moving the same manual labor into a different window of the day. The kind that actually compounds is narrower and less glamorous than the tool demos suggest.

Here is what I have running right now, what it costs, and where it breaks.

## The Stack I Actually Use

Four tools, no more. I tried nine over a two-year stretch and kept four.

**1. A scheduling layer.** I publish on a fixed cadence — two long posts a week, one short update. Buffer handles the social side; the blog itself runs on WordPress with WP-Cron for timed publishing. Total cost: about twelve dollars a month. The scheduling layer is the least exciting part of the stack and also the part that has never once failed me.

**2. A research and outline assistant.** I use a single LLM with a fixed prompt template to turn a seed keyword into an outline with H2s, a suggested angle, and a list of questions the post should answer. I do not let it write the post. The outline takes about four minutes instead of twenty-five. Cost: API usage, roughly eight dollars a month at my volume.

**3. A templated image pipeline.** Canva templates with locked brand elements, triggered by a Zapier webhook when a post moves to "draft" status. Featured image, Pinterest pin, and one social graphic, generated in about ninety seconds. Cost: Canva Pro plus Zapier, roughly twenty-two dollars a month.

**4. A repurposing queue.** One long post becomes four shorter pieces: a LinkedIn post, a short-form script, an email newsletter segment, and a thread. I batch these on Sundays. The automation here is a spreadsheet that tracks which source post each derivative came from and when it last ran, so I do not accidentally repost the same piece twice.

Total monthly cost: around forty-two dollars. Time saved after setup: about twelve hours a week, most of it in the image and repurposing steps.

## The Step That Refuses to Automate

Writing the first draft. I have tried every approach: full AI drafts, sentence-by-sentence generation, voice-to-text dumps fed into a model for polishing. The drafts that come back are coherent and lifeless. They rank adequately for low-competition terms and they do not build an audience. Every post that has ever brought me repeat readers was written by hand in a text editor with the outline on one side of the screen.

I now use AI to generate the outline, three to five reference links, and a list of objections a skeptical reader might raise. Then I write. The writing takes the same two to three hours it always did. What changed is that I no longer spend forty minutes staring at a blank document deciding what to say, because the outline already settled that.

This is the honest limitation I would put in front of anyone: **automation did not make me faster at writing. It made me faster at everything around writing, which protected the writing time instead of crowding it.** If your goal is to publish more by writing less, the tools will help you publish more of nothing. If your goal is to write the same amount but stop losing two evenings to image resizing and social scheduling, the tools will give you those evenings back.

## How I Set It Up (In Order, Because Order Matters)

1. **Nail the cadence before touching a tool.** I published manually for three months on a fixed schedule. Only after the schedule was real did I automate it. Automating a schedule you do not actually keep just produces silence on a timer.
2. **Build the outline prompt last, not first.** I wrote thirty posts by hand, then reverse-engineered what I actually needed from an outline assistant. The prompt I use now is four sentences long and specific to my niche. Prompts borrowed from other creators' templates never fit.
3. **One tool per bottleneck.** I added the image pipeline only after I measured that images were taking me ninety minutes a week. I added repurposing tracking only after I reposted the same thread twice and got called out for it. Never install a tool to solve a problem you have not measured.
4. **Keep a manual override for everything.** Every automated step has a documented fallback: if Zapier fails, I can build the image set in twelve minutes by hand; if the outline API is down, I outline on paper. A single broken integration should never block a publication.

## Numbers From the Last Quarter

- Posts published: 24 (target was 24, hit exactly)
- Time spent writing: 71 hours total, about 3 hours per post
- Time spent on images, scheduling, and repurposing: 14 hours, down from roughly 55 before automation
- Subscriber growth: 18% over the quarter, which I attribute mostly to the repurposing queue keeping old posts in circulation

I do not have a clean A/B on whether automation improved reach. I can say that publishing consistently — which the automation made possible — correlated with growth, and that the growth stopped during a two-week period when I disabled the scheduling layer to test. That is not proof, but it is the closest I have.

## The Trade-Off Nobody Mentions

Automation makes your content more uniform. My posts now have the same image dimensions, the same intro structure, the same call-to-action block. That consistency helps a small operation look professional. It also means my best-performing post and my worst-performing post look almost identical, and a reader has no visual signal for when I am phoning it in versus when I have something important to say. I am currently experimenting with breaking the template once a month on purpose — a different format, a longer image, no CTA — to see whether that variation earns attention I am otherwise trading away for efficiency.

If you are starting from zero: do not automate yet. Write ten posts by hand, find out which steps actually eat your time, then automate those specific steps. The tools will still be there when you are ready, and they will be cheaper.
