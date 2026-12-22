# Automation side hustles

# How I Built an Automation Side Hustle That Earns While I Sleep

I first stumbled into automation while looking for ways to stop exchanging every extra hour for a fixed dollar amount. What started as a curiosity about saving time turned into a consistent side income stream that still runs in the background today. If you’re comfortable with a little scripting and enjoy solving repeatable problems, this path is worth a serious look.

### The core idea
I identified a task that local businesses or online creators performed manually, every single week, and that had a predictable rhythm. For me, it was generating weekly performance summary PDFs for small marketing agencies. They were copying data from spreadsheets, pasting it into templates, and emailing the result to clients—every Monday, without fail.

I built a script that pulled the latest numbers from a Google Sheet, formatted them into a clean PDF, and dropped the file into a shared folder—all without any manual clicks. The agencies kept their usual routine; the script just removed the tedious middle work.

### Tools I used (and why they stuck)
- **Google Sheets** as the data source. Most businesses already use it, so there was no new software to learn on their end.
- **Python** with `pandas` for data manipulation and `reportlab` for PDF generation. I kept the script under 40 lines, which meant fewer moving parts and easier debugging.
- **Zapier** for the final trigger. Once the sheet updated, Zapier ran the Python script automatically and emailed the PDF to the client.
- **GitHub** for version control. I could push updates without breaking the flow, and the agencies never needed to see any code.

### The first paying client
I approached three agencies in a nearby business district. I didn’t lead with “I do automation.” Instead, I said I could save them roughly two hours a week on report formatting, and I’d charge a flat $250 per month for the service. One said yes immediately. The other two wanted to see a sample first, so I built a dummy PDF using publicly available data, sent it over, and both signed on.

Within the first month, I was at $750 per month with just three clients. The work took me about an hour to set up initially, and then maybe fifteen minutes every two weeks to check that the scripts were still running and the data formats hadn’t shifted.

### One honest limitation
The trade-off that caught me off guard was client-side data hygiene. If the agency’s internal team entered numbers incorrectly or changed column headers without notice, the script would error out or produce a malformed PDF. I had to build a simple “last-run status” email so I’d know immediately if something went wrong, and I charged a small monthly fee for “data health checks.” It wasn’t a dealbreaker, but it meant the arrangement required a minimal level of ongoing communication that I hadn’t fully anticipated when I first pitched the idea.

### How you could start today (without quitting your day job)
1. Pick one repetitive task a client or audience already does weekly.
2. Document the exact steps, inputs, and desired output.
3. Choose the simplest toolchain that can handle those inputs without requiring new software licenses—often a spreadsheet plus a lightweight script.
4. Offer a “first month free if it doesn’t save you time” guarantee. It lowers the barrier and gives you real usage data.
5. Once you have one repeatable process, package it. You can raise rates, add more clients, or automate the next task using the same framework.

The goal isn’t to build a complex, self-running empire from day one. It’s to identify one friction point, replace the manual hours with a script or workflow, and capture the value of those recovered hours. If the first one works, the next becomes easier, and the one after that even more so
