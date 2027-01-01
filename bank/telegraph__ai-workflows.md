# AI workflows

# Building an AI Workflow That Runs While You Sleep

The first automation I built copied form entries into a spreadsheet and drafted an email. It took me a weekend to set up, and it cut my weekly admin work from six hours to about forty-five minutes. I have been running variations of this system ever since.

Here is the exact workflow I use, with the tools and numbers I rely on.

## The setup

I use a six-step chain. A lead fills out an intake form, and the system handles research, drafting, and logging before I ever open my inbox.

**Tools:**
- Intake form: Typeform
- Automation glue: Make.com
- Research: Perplexity
- Writing: Claude
- Logging: Google Sheets
- Sending: Gmail

**The flow:**

1. A new form submission triggers a scenario in Make.
2. Make passes the lead’s name, company, and website to Perplexity with this prompt: *"Summarize what this company does and list three recent projects or public mentions. Keep it under 120 words."*
3. Perplexity returns the research summary to Make.
4. Make sends the lead details plus the research to Claude with this prompt: *"Write a short, cold outreach email. Reference one specific detail from the research. Tone: helpful, not salesy. Max 150 words. Include a clear call to action."*
5. Claude’s draft lands in a new row in Google Sheets, with columns for lead name, company, research summary, draft email, and approval status.
6. I open the sheet, approve or edit the draft, and click a button in Make to send it through Gmail.

## The numbers

Before this workflow, I spent roughly ninety minutes each morning researching leads and writing outreach by hand. After the workflow was stable, that same volume took me about twelve minutes: mostly scanning the sheet and clicking send. That is roughly an 85 percent reduction in active time.

I run about forty leads per week through it. The AI drafts need light editing about one time in five—usually to tighten the call to action or fix a name spelling. The other four times, I send them as-is.

## One honest limitation

The biggest trade-off is trust. Perplexity sometimes misstates a company’s focus, and Claude occasionally invents a project that does not exist. Because of that, I never let the system send automatically. The human approval step is non-negotiable. You save the time of writing from scratch, but you still have to spend a few minutes verifying facts. If you remove that step, you risk sending outreach with wrong details, which damages credibility faster than sending nothing at all.

## How to start

Pick one repetitive task you do at least three times a week. Map out the exact steps you take, then automate only the parts that follow a clear rule. Connect two tools first—say, a form and a spreadsheet—before adding AI writing or research. Once the data moves reliably, layer in the prompts. That sequence keeps the system debuggable when something breaks, and it will break eventually.

The goal is not to remove yourself from the process. It is to make sure you only do the parts that actually require your judgment.
