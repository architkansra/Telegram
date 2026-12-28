# Automation side hustles

# Automation Side Hustles: The Setup I Use

The first automation I sold was a workflow that copied new form submissions into a spreadsheet, assigned a lead owner based on round-robin logic, and sent a welcome email. I charged $250 for the build and $60 a month to keep it running. That single workflow paid for my tooling stack for the first six months, and it taught me the pattern I still use today.

I run six active automations for small clients. Together they bring in roughly $1,000 to $1,400 per month in recurring fees, plus occasional setup projects. Here is how I find, build, and maintain them.

## The workflow I follow

Every side-hustle automation starts with a manual task that a business owner does repeatedly. I look for three signals: the task happens at least weekly, it moves data between two apps, and the owner complains about forgetting steps.

My standard process:

1. **Shadow the task.** I watch the client do the work once while I take notes. I write down every click, every copy-paste, and every decision point.
2. **Map the apps.** I list the source app, any intermediate app, and the destination app. Common combinations in my work are Typeform to Airtable, Gmail to Google Sheets, and Shopify to Slack.
3. **Build a dummy version.** I create test records in a sandbox account so I do not mess with live customer data.
4. **Construct the automation.** I use Make for multi-step logic because it handles routers and filters better than simpler tools. For single-step tasks, Zapier works fine.
5. **Add error handling.** I set up a fallback email notification so I know immediately if a step fails instead of finding out days later.
6. **Handoff and document.** I record a short Loom video showing the client how to pause the scenario, where to find logs, and who to contact if something breaks.

## Tools and pricing

My stack stays small. I pay for Make, Airtable, and a domain for a basic landing page. I do not build custom software unless a client specifically asks for it, because maintaining code eats time that I would rather spend on new setups.

Pricing model:

- **Setup fee:** $200 to $800 depending on the number of steps and apps involved.
- **Monthly maintenance:** $40 to $120 per automation. This covers monitoring, minor fixes, and one requested change per month.
- **Extra changes:** Billed hourly at $75.

A simple two-step sync might take me two hours to build and test. A four-step workflow with conditional logic and error handling can take eight to twelve hours. I quote based on the mapped steps, not on hours, so the client knows the cost upfront.

## One honest limitation

Automation side hustles are not passive income. They are lower-maintenance than client services, but they are not set-and-forget. When an app changes its API, when a client adds a required field to a form, or when a webhook silently stops firing, I have to fix it. One broken scenario can consume an entire Saturday. I price my maintenance fees to account for that reality, and I tell clients upfront that I support the automation but do not guarantee zero downtime.

## How to start

Pick one manual task you have seen a business owner do. Record a video of them doing it. Build a version that moves the data automatically. Charge a setup fee and a small monthly keep-alive fee. Repeat until the monthly revenue covers your time, then add another.

The advantage of starting small is that a single broken automation will not ruin your month, and each one teaches you where the next client’s pain points live.
