# AI workflows

# How I Built an AI Workflow That Handles My Repeatable Work

I used to spend mornings copying form submissions into a spreadsheet, then drafting follow-up emails by hand. It took about forty-five minutes per client, and half of that time was just retyping details I had already read. I decided to stop doing that work myself.

Here is the workflow I built, what it costs, and where it still needs me.

## The setup

I use four tools connected by Make.com:

- **Tally** for the intake form
- **Make** as the automation glue
- **Claude** for summarizing and categorizing the submission
- **Notion** for the project record
- **Gmail** for the first reply

## The steps

1. A client fills out the intake form.
2. Make watches for a new submission and pulls the text into Claude.
3. Claude returns a one-paragraph summary, a project type tag, and an estimated budget tier.
4. Make creates a new page in Notion with the client’s raw answers and Claude’s summary.
5. Make drafts a Gmail reply using a template that inserts the client’s name and project type.

I open the draft, check the summary against the form, and hit send. The whole process now takes me about three minutes per client instead of forty-five.

## The numbers

I handle roughly twelve intakes per month. Before automation, that was about nine hours of manual copying and email drafting. Now it is roughly thirty-six minutes of review time, plus the occasional fix when a form field changes.

The stack costs about fifty dollars per month between Make and Claude. Notion is free at my usage level. I recovered that cost in the first month just from time saved.

## The honest limitation

Claude occasionally misstates a client’s budget or misses a nuance in their answers. I never send the draft without reading it first, which means the workflow saves time but does not remove human oversight. The trade-off is speed versus total hands-off automation: I get the speed, but I still have to check the work.
