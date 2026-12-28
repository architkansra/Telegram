# Content automation

# How I Automate Content Publishing Without Losing Quality

I used to spend Tuesday mornings copying drafts from a spreadsheet into WordPress, formatting headlines, and scheduling social posts. It took four hours every week, and half that time was just moving text between boxes. I built a system that handles the mechanical work while I keep the editorial decisions. Here is exactly how it works, what it costs, and where it falls short.

## The setup

I run the whole pipeline from a Google Sheet. The sheet has six columns: topic, target keyword, word count, tone, status, and published URL. When I change a row's status to "Ready," a Make scenario watches for that change and starts the automation.

The scenario sends the topic and keyword to a large-language-model API with a system prompt I wrote once and saved as a template. I set temperature to 0.7 and max output to 1,800 tokens, which usually lands around 700 to 900 words. The API returns a draft, which the automation writes into a second tab of the same sheet labeled "Drafts."

I open that tab, read the draft, and make three kinds of edits: I cut repetitive transitions, add one specific example from my own work, and write the final headline. That review takes me about twelve minutes per article. When I mark the row "Approved," the same Make scenario pushes the post to WordPress through the REST API. It creates the post as a draft, assigns the category I selected in the sheet, and sets a featured image by pulling a URL from Unsplash based on the keyword.

Finally, the automation takes the featured image and a 280-character summary I pre-wrote in the sheet, and sends them to Twitter and LinkedIn via their APIs. The WordPress post is scheduled for the next morning at 8:00 local time.

## The numbers

- **Setup time:** about eight hours total, mostly debugging API connections and writing the prompt template.
- **Monthly tool cost:** under $30 for Make, the AI API usage at my volume, and image lookups.
- **Time spent per article:** roughly fifteen minutes, down from forty-five minutes manually.
- **Weekly output:** I queue ten articles at a time and let the system drip them out over two weeks.

## One honest limitation

The biggest trade-off is voice drift. The AI writes clean, grammatically correct prose, but it tends to sand down the rough edges that make writing feel human. If I do not personally add a specific example or a strong opinion in the review step, the published piece reads like competent generic content. I treat the automation as a first-draft engine, not a replacement for my judgment. Without that manual review pass, the time savings disappear because I spend twice as long fixing bland posts after they go live.

## What I would do differently if I started over

I would buy a custom domain for the webhook endpoints instead of using the default Make URLs, because I had to rebuild one scenario after a platform update changed the endpoint structure. I would also start with only one social channel instead of two; debugging duplicate posts across Twitter and LinkedIn cost me an entire afternoon.

If you want to copy this, start with a single sheet, one scenario, and one destination. Add the second social network only after the first article publishes without errors. The automation is only as good as the prompt and the review you are willing to do yourself.
