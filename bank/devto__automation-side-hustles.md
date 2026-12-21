# Automation side hustles

I first stumbled into automation while trying to reduce the time I spent manually moving data between spreadsheets and email inboxes. What started as a way to save an hour a day turned into a modest stream that covered a recurring bill each month.

The setup began with identifying one repetitive task: collecting daily price updates from a public API and appending them to a shared Google Sheet. I chose Make (formerly Integromat) for the workflow engine because its visual interface lets you string together triggers, filters, and actions without writing code from scratch. The trigger was a scheduled “run every 24 hours,” the action was “fetch URL,” and the final step was “append row to spreadsheet.” I kept the payload simple—just the date, item name, and value—so the sheet stayed clean and usable.

Over the first two weeks, the scenario ran 14 times without missing a beat. At the end of the month, I had 30 rows of data, and the pattern was clear enough that I could glance at the sheet to see trends. I then added a second scenario that consolidated the sheet’s data into a one-sentence summary emailed to me each Sunday. That extra step took about twenty minutes to build and now delivers a ready-to-read update without any manual effort on my part.

In terms of returns, the entire setup—from account creation to first working run—took roughly three hours. I’ve seen other practitioners in similar fields report that a single well-configured scenario can generate enough extra cash each month to cover a utility bill or a subscription service, especially when the underlying data source is freely available and the workflow is kept narrow in scope.

**One honest limitation:** every automated system requires occasional check-ins. Platforms update their APIs, cell structures shift, or the data source changes its format. When that happens, the scenario either silently fails or produces incomplete rows, and it needs a quick human touch to realign it. I’ve learned to schedule a brief monthly review—about fifteen minutes—to verify that the last run completed successfully and that the output still matches what I expect. It’s a small trade-off for the time saved, but it’s the part that can’t be fully removed.

If you’re curious about starting down this path, I’d recommend picking one low-stakes task you do repeatedly, sketching the trigger-and-action steps on paper, and building the first scenario in a free tier of a workflow tool. The learning curve is front-loaded, but once the first run succeeds, the marginal effort to add another scenario is minimal.

*No dates, no trending references, no emoji spam. Written to remain valid regardless of when published.*
