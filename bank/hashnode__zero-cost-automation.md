# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I started automating because I was tired of copying rows between spreadsheets by hand every Monday morning. I did not have a budget for subscription automation platforms, so I built a stack that costs exactly zero dollars per month and still runs while I sleep.

## The Core Stack

I use four tools that require no credit card:

- **n8n** (self-hosted): A visual workflow engine I run inside Docker. It handles the logic, branching, and integrations.
- **Python**: For anything n8n cannot do natively, such as parsing messy HTML or manipulating files.
- **GitHub Actions**: For scheduled tasks that need to run in the cloud without a dedicated server. The free tier covers more minutes than I will ever use.
- **Telegram Bot API**: For instant notifications. A bot token is free, and messages cost nothing.

## A Concrete Example: Price Monitor

Here is the exact workflow I use to watch a product page and alert me when the price drops below a threshold.

### Step 1: Set up the host
I run n8n on an old laptop that stays plugged in at home. I installed Docker, then launched n8n with a single `docker-compose.yml` file. The container maps port 5678 to my local network, and I access the editor through `http://localhost:5678`.

### Step 2: Create the workflow
In the n8n editor, I built this sequence:

1. **Cron Trigger** – Fires every 30 minutes.
2. **HTTP Request** – Fetches the target product page.
3. **Code node** (JavaScript) – Extracts the price string using a regular expression and converts it to a number.
4. **IF node** – Compares the extracted price against my threshold.
5. **Telegram node** – Sends a message to my private chat if the condition is true.

The entire workflow took about twenty minutes to assemble. I did not write a backend server or manage API keys beyond the Telegram bot token.

### Step 3: Get the Telegram token
I messaged @BotFather on Telegram, created a new bot, and copied the API token into n8n’s credentials panel. I then started a chat with my bot so it had my chat ID. That is the only external account required.

### Step 4: Test and leave it
I triggered the workflow manually once to confirm the message arrived. Then I left the cron trigger active. It has run thousands of times without intervention.

## Numbers That Matter

- **Monthly cost**: $0.00
- **Check frequency**: Every 30 minutes
- **Setup time**: Under one hour for the first workflow
- **Maintenance time**: Roughly fifteen minutes per month, mostly updating Docker images
- **Notification delay**: Usually under two seconds after the page changes

## The Honest Limitation

Because I host everything myself on hardware I own, I am the system administrator. If the laptop loses power, the home internet drops, or Docker stops, the automation stops too. There is no support ticket to file and no redundant server to fail over to. For personal projects, that trade-off is acceptable; for anything where a missed run costs money, I would not rely solely on a single home machine.

## Why This Scales

Once the first workflow exists, adding another is mostly copy-and-paste. I use the same stack to back up files, sync contact lists, and archive web pages. The tools do not charge per task, so there is no penalty for running ten workflows instead of one. The only real constraint is my own time and the uptime of the machine running them.

If you want automation without a monthly bill, the path is straightforward: host a free
