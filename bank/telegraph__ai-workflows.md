# AI workflows

# My AI Workflow System: Tools, Steps, and the Trade-Off

I used to spend Tuesday mornings copying data from form submissions into a spreadsheet, then drafting follow-up emails by hand. It took four hours. I hated it. So I built a system that does it for me.

Here is how it works, tool by tool.

**Step 1: Capture**
A visitor fills out a form on my site. I use Tally because it is free and sends webhooks. The submission triggers a scenario in Make.com.

**Step 2: Enrich**
Make sends the name and email address to Perplexity via API. Perplexity searches for the person’s company and recent public projects, then returns a one-paragraph summary.

**Step 3: Draft**
That summary and the original form answers go into Claude. I give it a strict prompt: write a 120-word reply, mention one specific detail from the research, and end with a Calendly link. Claude outputs the draft.

**Step 4: Review and send**
The draft lands in a Notion database with a status of “Pending.” I open it, change one sentence if the tone feels off, and click send through Gmail. The whole chain runs in under two minutes.

I run three versions of this workflow. The second handles content research: I drop a topic into Notion, Make pulls competing articles via RSS, Perplexity extracts the main arguments, and Claude assembles an outline with H2 headings and word-count targets. The third processes invoices: Gmail forwards PDFs to Make, an AI model reads the totals and vendor names, and the data populates a Google Sheet for my accountant.

The numbers are real. Before automation, I spent roughly six hours a week on intake, research, and admin. Now I spend about forty-five minutes, mostly reviewing outputs. My output has not dropped; I publish the same number of articles and answer the same number of leads.

There is one honest limitation. The system saves time, but it creates a new bottleneck: my attention. I still have to read every AI-generated draft before it goes out. If I skip that step, the model invents client details, confuses two companies with similar names, or writes a follow-up that sounds robotic. Automation handles the grunt work, but it does not remove the need for a human gatekeeper.
