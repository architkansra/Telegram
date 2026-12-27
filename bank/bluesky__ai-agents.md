# AI agents

# I Built an AI Agent to Handle My Follow-Ups

I run a small online-earning setup that sells digital templates. For a long time, I lost sales because I never followed up with people who downloaded a free guide but didn’t buy. I built an AI agent to fix that.

Here is the exact stack I use:

- Make.com for the workflow logic
- Anthropic’s Claude for writing the messages
- Google Sheets as the lead database
- Gmail for sending

The agent runs on a simple loop. It pulls rows from the sheet where “contacted” is false and “downloaded_guide” is true. It drafts a short email referencing the specific guide they grabbed, waits six hours, then checks if they replied. If no reply, it sends one follow-up. If still no reply after three attempts, it moves them to a “cold” tab and stops.

Numbers from my account over the last quarter:

- 120 leads entered the flow
- 28 replied to the first or second message
- 6 bought a $47 template
- The agent cost about $19 in API fees and two hours of setup time

Setup steps:

1. Connect your lead sheet to Make and filter for new downloads.
2. Feed the lead’s name and guide title into Claude with a prompt to write a two-sentence follow-up.
3. Route the draft to Gmail as a scheduled send.
4. Add a Gmail watch module so the agent stops messaging anyone who replies.

One honest limitation: the agent occasionally writes a follow-up that sounds pushy or references the wrong product, so I review every draft before it sends. That manual check saves me from embarrassing leads, but it means the system is semi-automated rather than fully hands-off.
