# Automation tips

# Automation tips that actually save me hours

I run a solo content pipeline, and these three automations stuck:

1. Text expansion for replies and templates (Espanso). One trigger, `:sig`, expands to my full signature block. Saves roughly 40 keystrokes per use.
2. A cron job at 06:00 dumps overnight RSS into a plain text file I scan in five minutes. No feed-reader tab creep.
3. A Make.com scenario: new form submission → Notion row + Slack DM. Replaced about twelve manual copy-pastes per day.

The trade-off: every automation needs a manual "break glass" path. When a field changes or a service throttles, I burn an hour debugging. So I only automate steps I have done by hand at least ten times.
