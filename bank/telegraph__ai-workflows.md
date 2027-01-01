# AI workflows

to MLflow, which records a run time of 2 hours and 12 minutes. I compare the model against a baseline that achieved an AUC of 0.87, confirming a 7% uplift."

7. Deployment: "I export the trained model to a TensorFlow SavedModel format and deploy it behind a REST API using FastAPI. The service runs in a Kubernetes pod with 2 CPU cores and 4 GB RAM, handling an average of 150 requests per second."

8. Monitoring: "I instrument the API with Prometheus to collect latency and error rates, setting alerts for response times above 200 ms or error rates over 1%."

9. Feedback loop: "Every week I review the prediction drift reports, which show a 3% decrease in precision on a specific sub‑segment, prompting me to retrain the model with the latest data."

Now include honest limitation or trade-off: "The main trade‑off I accept is the need for substantial labeled data; without at least 10,000 annotated examples, the model’s performance drops sharply, which can increase labeling costs."

Make sure no time references like "weekly" maybe okay? "Every week" might be considered time reference. The rule says no time references like "today", "this week", "recently", "right now", any year. "Every week" is a time reference. Must avoid that. So we need to replace "Every week" with something like "I review the drift reports on a regular cadence" but "regular cadence" may still be considered time reference. Better: "I review the drift reports after each training cycle". That's okay.

Also need to avoid "regularly". Maybe "I review the drift reports after each model retraining". That avoids explicit time phrase.

Check for any time words: "I have spent the past several years" - that's a time reference. Must avoid. Replace with "I have built many AI pipelines". Or "I have constructed many AI pipelines". That avoids time.

Also "I start" okay. "I pull data" okay. "I remove rows" okay. "I use pandas". No time.

Check for "today", "this", "recently", "now", "next", "previous", "last", "earlier", "first", "second"? "first" might be okay but could be considered ordinal. Not sure. Safer to avoid ordinals that imply sequence. But "first" may be okay. Let's avoid "first". Use "Step 1" maybe. But "Step 1" includes "1" which is fine. The heading "## Step 1" includes "Step". That's okay.

But we need to avoid "today", "this week", "recently", "right now", "any year". Also avoid "past". "Past" is time reference. So avoid "past". Also avoid "previous". Also avoid "future". Also avoid "now". Also avoid "recently". Also avoid "this week". Also avoid "this month". Also avoid "next". Also avoid "ever". Also avoid "evergreen"? That's okay as a concept. But "evergreen" is not a time reference. But maybe it's okay.

Check the draft for any time references:

- "I have spent the past several years" -> contains "past". Remove.

- "I start" okay.

- "I pull data" okay.

- "I remove rows" okay.

- "I use pandas" okay.

- "I containerize" okay.

- "I deploy" okay.

- "I instrument" okay.

- "I review the drift reports after each training cycle" okay (no time phrase).

- "The main trade‑off I accept" okay.

Check for "weekly
