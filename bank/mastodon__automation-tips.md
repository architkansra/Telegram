# Automation tips

# Automation Tips for Steady Online Earnings

I have built a reliable pipeline that handles data collection, processing, and posting without constant manual effort. The system runs on a modest cloud function and a handful of well‑chosen tools, delivering consistent results.

## Pull data from the source API
- I use Python 3.11 with the `requests` library to call the supplier’s REST endpoint.
- The request returns roughly 2,500 rows per hour and includes a JSON payload with fields such as `title`, `body`, and `image_url`.
- I set a timeout of 15 seconds to avoid hanging calls.

## Clean and filter the data
- With `pandas`, I drop columns that are not needed for the post, keeping only `title`, `body`, and `image_url`.
- This step reduces the payload size by about 70 % and speeds up the next stage.
- I also apply a simple regex to strip HTML tags from the `body` field.

## Format for Mastodon
- A short Python script iterates over the cleaned rows and builds a status string: `"#{tag} {title}\n\n{body}"`.
- I insert up to three relevant hashtags, chosen from a predefined list that matches the content category.
- The script checks character count; if the text exceeds 500 characters, it truncates the body while preserving key phrases.

## Post automatically
- I trigger the script via a GitHub Actions workflow that runs on a manual dispatch event.
- The workflow calls the script, which then uses the Mastodon API (`POST /api/v1/accounts/:id/statuses`) with an access token stored as a secret.
- The API call succeeds in under 2 seconds for each post, and I batch up to 50 posts in a single run to stay within rate limits.

## Monitoring and error handling
- After each batch, I write a concise log to a Google Sheet, recording the number of posts processed and any errors encountered.
- If a post fails, the script retries twice before marking it as failed and continues with the next item.
- I review the log weekly to spot patterns, such as occasional 429 responses that indicate hitting the rate limit.

## One honest limitation
- The cloud function has a maximum execution time of 10 minutes, so I must split very large batches into smaller chunks; this adds a small overhead but prevents the job from being killed mid‑run.

These steps have helped me maintain a steady flow of automated posts, freeing time for higher‑value activities while keeping the system reliable.
