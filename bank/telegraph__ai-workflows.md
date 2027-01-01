# AI workflows

# How I Built an AI Workflow That Runs My Content Pipeline

I run a small niche publishing site, and for a long time I was the bottleneck. I did the research, the outlining, the drafting, and the formatting myself. It took four hours to produce one article, and I could only manage two pieces a week. I built an AI workflow to handle the mechanical parts so I could focus on editing and publishing.

Here is the exact stack I use and the steps that run every time.

**Tools**
- Notion: topic database and editorial calendar
- Make.com: automation glue between apps
- Perplexity: research and source gathering
- Claude: outlining and drafting
- WordPress: final publishing destination

**The workflow, step by step**

1. I drop a topic keyword into a Notion database. I include a category tag and a target word count. That row is the trigger for everything else.
2. Make.com watches the Notion database. When a new row appears, it sends the keyword to Perplexity with a saved prompt asking for statistics, quotes, and source URLs.
3. Perplexity returns the research bundle. Make.com passes that bundle to Claude along with my outline template prompt. Claude generates a structured outline with H2 headings, bullet points, and suggested source placement.
4. I open the outline in Notion. I spend about fifteen minutes cutting weak sections, adding one personal example, and reordering points. I do not let AI decide the narrative arc.
5. I feed the edited outline back to Claude section by section. I ask for a first draft of each H2 separately, with a strict instruction to avoid corporate phrasing like "in today's digital landscape" or "it is important to note."
6. Once all sections are drafted, I paste the full text into a WordPress draft via Make.com. The post status is set to pending review.
7. I do a final read-through in WordPress, add internal links to older posts, set the featured image, and publish.

**Numbers I track**
- Articles per month: 8
- Human time per article: 45 minutes, down from roughly four hours
- Monthly tool cost: approximately $60 across Notion, Make.com, Perplexity, and Claude
- Prompt templates saved: 12, stored in a plain text file so I can swap them in without rebuilding the automation

**The honest limitation**
AI drafts tend to sound generic unless I spend time injecting specific examples and personal case studies. If I skip that step, engagement drops and the content blends in with everything else. I now budget twenty minutes per piece just for original examples, which means the workflow saves time but does not eliminate the need for a human voice.

If you are building something similar, start with one trigger and one destination. Do not try to automate the entire publishing stack on day one. Connect Notion to one AI tool, get that stable, then add the next step.
