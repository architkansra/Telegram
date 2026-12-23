# Content automation

# How I Automated 80% of My Content Pipeline (And the 20% I Still Do by Hand)

I run a content operation that publishes across a blog, an email list, and two social channels. At peak, I was spending roughly 25 hours a week just moving drafts between tools and formatting posts. That number is now closer to 5, and the quality did not drop. Here is the exact stack and the one place I refuse to automate.

## What I Actually Automated

I automated logistics, not judgment. The distinction matters. Every piece of content still has a human idea, a human angle, and a human edit. What disappeared was the copy-paste layer between tools.

The pipeline has six stages:

1. **Idea capture.** A Notion database with five fields: topic, angle, target reader, one-sentence thesis, and source link. Ideas get dumped in 30 seconds. No formatting.
2. **Batch selection.** I pick five ideas at a time and tag them "queued." That is the only decision point before drafting begins.
3. **First draft generation.** A Make.com scenario watches the Notion database. When an idea is tagged queued, it sends a structured prompt to an AI model along with my brand-voice document (a 600-word style guide with examples of openings I like and openings I hate). The model returns a draft into a Google Doc. This takes about 90 seconds per post.
4. **Human edit.** I spend 20 to 30 minutes per draft. I rewrite the opening, cut generic filler, add one specific anecdote or number from my own experience, and verify every claim. The AI draft is a scaffold, not a finished product.
5. **Publishing.** A second Make.com scenario pushes the edited Google Doc into WordPress via the REST API, sets the category, adds a featured image pulled from a Canva template folder, and saves as a draft. I review in WordPress for 5 minutes, then hit publish.
6. **Distribution.** Excerpts and links go out to LinkedIn and X automatically. The email newsletter is compiled from the week's published posts and sent as a digest.

Total hands-on time per post: roughly 35 minutes. Previously: roughly 4 hours.

## The Tools and What Each One Costs

- **Notion** for idea storage: free tier works for a solo operator.
- **Make.com** for orchestration: $16 per month covers my scenario volume (around 800 operations per month).
- **OpenAI API** for drafting: roughly $4 to $6 per month at my volume, using a mid-tier model. Cheaper models produce drafts I spend more time fixing, so the math favors the better model.
- **Google Docs** as the draft surface: free, and it is the one place where my editor and I collaborate.
- **WordPress REST API** for publishing: built in, no extra cost.
- **Canva Pro** for featured images: $13 per month. The template system is the real feature, not the editor.

Total monthly cost: around $33. That replaced roughly 60 hours of labor per month.

## The Prompt That Actually Works

The biggest mistake I made early on was asking for "a blog post about X." The output was generic and unusable. The prompt that works has four parts:

1. **Role and voice.** "You are a practitioner writing for other practitioners. Use first person. Short paragraphs. No hype words."
2. **Structure.** A fixed outline: hook (one concrete scene), problem, three numbered steps with specifics, one limitation, closing thought. I hand it the outline rather than asking it to invent one.
3. **Inputs.** The idea, the thesis, the target reader, and three bullet points of evidence or personal experience I want included. The model cannot invent my experience; it can only shape it.
4. **Constraints.** Word count range (900 to 1100), no section longer than 200 words, no bullet lists longer than five items, banned phrases listed explicitly.

I keep this prompt in a text file and version it like code. When output quality drifts, I adjust one constraint at a time and test on three old ideas.

## Where I Draw the Line

Two things I will not automate:

**The opening paragraph.** The hook is the highest-leverage sentence in any post. AI openings are grammatically fine and emotionally dead. I write every first paragraph by hand, usually starting from a specific moment: a number I saw, a mistake I made, a client question. If the opening is weak, the rest of the post does not matter.

**Fact-checking.** The model will confidently cite statistics
