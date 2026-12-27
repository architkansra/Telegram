# Automation side hustles

# Automating Your Side Hustle Income

I have turned a modest $200 into $1,200 by automating repetitive tasks for a niche affiliate blog. The workflow starts with a Make.com scenario that watches the blog’s RSS feed and appends each new post to a Google Sheet. A second Make.com scenario then pulls the sheet rows and triggers a Buffer post to Twitter, scheduling each tweet with a 30‑minute delay. I pay $9 for the Make.com plan and $15 for Buffer, for a total of $24 in recurring costs.

The setup required three concrete steps:

1. Sign up for a free Make.com account and link the RSS and Google Sheets apps.
2. Build the first scenario: trigger on “New Item in Feed,” action “Add Row to Spreadsheet,” then add a “Delay” module set to 30 minutes.
3. Create the second scenario: trigger on “New Row in Spreadsheet,” action “Create Tweet” in Buffer, map the post title and URL, and enable the schedule.

Testing each scenario took about two hours, and the entire automation runs without manual intervention, freeing roughly 5 hours each week for content creation. That extra time translates directly into higher affiliate earnings.

The main limitation is the learning curve for Make.com’s visual builder; it takes several hours to become comfortable with filters and error handling. Additionally, the $24 monthly fee reduces net profit if the volume of posts is low, so I only recommend this approach when the time saved justifies the cost.
