# AI workflows

# My System for AI Workflows That Generate Online Income

I used to write every outline, draft, and follow-up email by hand. That changed when I connected a spreadsheet to a language model and set the whole thing on a schedule.

My current setup runs twelve separate AI workflows. Each one handles a repeatable piece of my online-earning process: turning client briefs into blog drafts, summarizing research into newsletter issues, and reformatting long-form articles into social posts. Together, they save me roughly eighteen hours of manual work every week.

Here is how I built them, what tools I use, and where the system still needs me.

## 1. Start with a repeatable task

I only automate work I have already done manually at least ten times. If a task changes every time, an AI workflow will break more often than it helps.

My first workflow took a simple content brief—topic, target word count, and three bullet points—and produced an 800-word draft. I had been doing this manually for freelance clients, so I knew exactly what the output needed to look like before I ever touched an automation tool.

## 2. Pick a small stack and stick to it

I use four tools:

- **Google Sheets** as the input database. Each row is one job: a URL, a keyword, or a client brief.
- **Make.com** as the automation layer. It watches the sheet and moves data between apps when a new row appears.
- **OpenAI’s API** as the generation engine. I send prompts through the API rather than using a chat window, which keeps the cost predictable and the output consistent.
- **Notion** as the output library. Finished drafts land in a database where I can edit, tag, and schedule them.

A single workflow run costs me about $0.08 to $0.15 in API fees, depending on length. I cap my monthly AI spend at $40 so a runaway loop never surprises me.

## 3. Map the flow in five steps

Every workflow I build follows the same shape:

1. **Trigger:** A new row is added to the Google Sheet.
2. **Fetch:** Make pulls any extra data it needs, such as the text of a webpage or the title of a video.
3. **Generate:** The data goes into a prompt template I wrote once and saved as a snippet. The model returns a draft.
4. **Review queue:** The draft is pushed to Notion with a status of “Needs Edit.” It does not publish automatically.
5. **Notify:** I get an email or Slack message that a new draft is waiting.

That review step is non-negotiable. I never let AI publish directly to a live site without a human reading it first.

## 4. Use prompt templates, not one-off prompts

I write my prompts once and reuse them across hundreds of runs. A template looks like this:

```
Write a 700-word blog post about {{Topic}}.
Target audience: {{Audience}}.
Tone: Practical, not promotional.
Include: an introduction, three numbered steps, and a short conclusion.
Do not use bullet points in the introduction.
```

The variables in double curly braces pull from the spreadsheet row. This keeps every output formatted the same way, which makes editing faster.

## 5. Track what actually earns

I label each workflow run with the project it belongs to. At the end of the month, I check which workflows produced content that generated revenue—either through client payments, affiliate clicks, or ad impressions. The workflows that do not earn their keep get rewritten or deleted.

Right now, three of my twelve workflows produce about 70 percent of my automated income. The rest handle support tasks like transcription and formatting.

## One honest limitation

The biggest trade-off is setup time. Building
