# Zero-cost automation

# Building a Zero-Cost Lead Capture Pipeline

The first automation I ever built cost exactly zero dollars. I needed a way to collect inquiries from a landing page and get notified immediately, but I did not want to enter a credit card for a trial that would expire in fourteen days. So I strung together four free tools and have been running the same pipeline ever since.

Here is the exact stack I used:

- Google Forms for intake
- Google Sheets as the database
- Google Apps Script as the glue
- Telegram Bot API for instant notifications

None of these require a paid plan to start. None of them ask for a credit card. The only constraint is that your data lives inside Google’s ecosystem, which means you are trading ownership for convenience.

## Step 1: Set the intake form

I created a Google Form with three fields: name, email address, and project budget. I then linked the form to a new Google Sheet so every submission lands in a row with a timestamp.

That sheet is the source of truth. If the notification chain breaks, the submissions are still there.

## Step 2: Create the notification bot

I messaged @BotFather on Telegram, created a new bot, and copied the API token. I then started a private chat with that bot and sent it one message so it knew my chat ID. I found the chat ID by calling `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and looking for the `"id"` inside the `chat` object.

## Step 3: Write the Apps Script

Inside the connected Google Sheet, I opened Extensions > Apps Script and replaced the default code with this:

```javascript
function sendTelegramNotification(e) {
  const token = 'YOUR_BOT_TOKEN';
  const chatId = 'YOUR_CHAT_ID';
  
  const name = e.namedValues['Name'][0];
  const email = e.namedValues['Email'][0];
  const budget = e.namedValues['Budget'][0];
  
  const message = `New lead:\nName: ${name}\nEmail: ${email}\nBudget: ${budget}`;
  
  const url = `https://api.telegram.org/bot${token}/sendMessage`;
  
  const payload = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify({
      chat_id: chatId,
      text: message
    })
  };
  
  UrlFetchApp.fetch(url, payload);
}
```

I saved the project, then clicked the clock icon to add a trigger. I chose `sendTelegramNotification`, set the event to "From form," and selected "On form submit."

## Step 4: Test and refine

I submitted the form myself. Within two seconds, my phone buzzed with the lead details. I repeated the test three times to confirm the trigger fired reliably. The total cost was zero dollars. The setup took about twenty minutes.

## The honest limitation

This pipeline works until it does not. Because it lives entirely inside Google’s ecosystem, you cannot move the logic to another provider without rebuilding it. Google also enforces daily quotas on Apps Script executions and URL fetches, so if your form suddenly receives hundreds of submissions per day, the script will stop firing and you will not get notified until you upgrade or switch architecture.

If you need full ownership and unlimited scale, you will eventually have to self-host something like n8n or write a Python script on a cheap VPS. But for a first automation, zero cost means zero risk. I still run this exact setup for low-volume projects, and it has never cost me a cent.
