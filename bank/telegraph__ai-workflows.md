# AI workflows

# My AI Workflow for Client Project Briefs

I used to spend two hours writing project briefs after every sales call. I would open a blank document, paste notes from the conversation, and try to turn a rambling discussion into a structured scope of work. It was slow, and I often missed a detail until the client pointed it out days later.

Now I run the same process through an automated workflow, and I spend about fifteen minutes reviewing what the system builds instead of writing it from scratch.

Here is the exact setup I use.

**Step 1: Capture the intake**

Clients fill out a Tally form after we agree to work together. The form asks for project goals, target audience, deliverables, deadline, budget range, and examples of work they like. Each submission creates a new record in Airtable with columns for every form field.

**Step 2: Route the data**

I use Make.com to watch for new Airtable records. When a record appears, Make sends the client’s answers to OpenAI’s API with a prompt I wrote once and saved as a template. The prompt instructs the model to produce a one-page project brief with four sections: objectives, deliverables, timeline, and assumptions. It also flags anything missing, such as a deadline or budget figure.

**Step 3: Generate the draft**

OpenAI returns the brief text, and Make pushes it into a Google Doc titled with the client’s name and project type. The document lives in a folder I check every morning. I also send a Slack message to myself with a link to the new doc so nothing sits unnoticed.

**Step 4: Review and send**

I open the Google Doc, read the AI draft, and edit where the client’s answers were vague. Usually that means tightening the scope or adding a revision limit. Once it looks right, I download it as a PDF and email it to the client for sign-off.

**The numbers**

For one client, the manual process took roughly 120 minutes. The automated version takes about 15 minutes of my time, mostly in the review step. I pay approximately $19 per month for Make and $20 per month for OpenAI API usage, which covers five to eight clients per week. At my hourly rate, the workflow pays for itself after the first project of the month.

**The limitation**

The AI sometimes misinterprets vague answers. If a client writes “something modern” or “quick turnaround,” the model guesses what those mean, and I have to catch those guesses before the brief goes out. The system saves time on drafting, but it does not remove the need for human judgment.
