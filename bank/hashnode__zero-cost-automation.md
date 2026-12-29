# Zero-cost automation

# Building a Zero-Cost Automation Workflow with n8n

I used to spend hours every week manually copying data from email attachments into spreadsheets, then emailing those spreadsheets to three different clients. It was tedious, error-prone, and frankly, boring. I needed a way to automate this without paying for expensive enterprise software or writing complex Python scripts from scratch.

The solution I found was **n8n**.

n8n is a workflow automation tool that I run on my own server. The best part? It is free if you host it yourself. I set it up using Docker, which means I didn’t have to pay for a SaaS subscription. I just needed a small VPS (Virtual Private Server) or even an old laptop running at home. For my use case, the free tier of a $5/month VPS was more than enough to handle my modest workload.

### How I Set It Up

The first step was installing Docker on my server. Once that was running, I pulled the n8n image and started the container. It took about five minutes. I then accessed the n8n interface via my browser, created an account, and I was ready to build.

I started with a simple trigger: **Gmail**. I connected my Gmail account using OAuth2. I configured the trigger to watch for emails with a specific subject line (e.g., "Invoice Attached"). When such an email arrived, n8n would fetch the attachment.

Next, I added a **Code** node. This is where n8n shines because it uses JavaScript. I wrote a short script to parse the PDF attachment. I used the `pdf-parse` library (which I installed in the n8n environment) to extract text from the PDF. The script extracted the invoice amount, date, and client name.

Then, I added a **Google Sheets** node. I connected my Google Sheets account and configured the node to append a new row with the extracted data. Finally, I added an **Email** node to send a confirmation email to the client, letting them know their invoice had been processed.

### The Tools and Steps

1.  **Hosting**: I used a $5/month VPS from a provider like DigitalOcean or Linode. Alternatively, you can run it on a Raspberry Pi at home for near-zero cost.
2.  **n8n Installation**: I used Docker Compose to manage the n8n container. The command was straightforward:
    ```bash
    docker run -it --rm --name n8n -p 5678:5678 -v ~/.n8n:/home/node/.n8n n8n/n8n
    ```
3.  **Connections**: I connected Gmail, Google Sheets, and Email services using their respective OAuth2 credentials.
4.  **Workflow Logic**:
    *   **Trigger**: Gmail Watch for new emails.
    *   **Process**: Code node to parse PDF and extract data.
    *   **Output**: Google Sheets to log data, Email to notify.

### One Honest Limitation

While n8n is powerful, it’s not entirely "no-code." If you want to do anything complex, like parsing unstructured data or handling errors gracefully, you’ll need to write some JavaScript. For simple tasks, the pre-built nodes are enough. But for my invoice parsing, I had to write a custom script. If you’re not comfortable with code, you might find the learning curve a bit steep at first. Also, since you’re self-hosting, you’re responsible for server maintenance, updates, and security. If your server goes down, your automations stop until you fix it.

### Why I Stick With It

The cost is virtually zero. I pay for the server, but that’s it. The flexibility is unmatched. I can connect to almost any API, run custom code, and scale as needed. I’ve since added more workflows: one that monitors my website’s uptime and sends a Slack message if it goes down, another that aggregates news from RSS feeds and posts them to a Notion page.

If you’re looking to automate repetitive tasks without breaking the bank, n8n is the tool I recommend. It’s robust, flexible, and truly free if you’re willing to manage your own infrastructure.

You can explore n8n further at [n8n.io](https://n8n.io).
