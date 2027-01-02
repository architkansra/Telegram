# Zero-cost automation

# Building a Zero-Cost Automation Engine with n8n and Open-Source Tools

I used to spend hours every week manually copying data from email attachments into spreadsheets, then emailing those spreadsheets to my team. It was tedious, error-prone, and completely unnecessary. Today, I run a fully automated workflow that handles this process for free, using a combination of **n8n** (self-hosted), **Google Sheets**, and **Gmail**.

Here is exactly how I built it, the specific tools I chose, and one honest trade-off you need to consider before starting.

### Why I Chose n8n Over Zapier or Make

Most people start with Zapier or Make because they are easy to set up. But they charge per task. If you run 1,000 workflows a month, that adds up. I wanted true zero-cost automation, so I chose **n8n**.

n8n is a workflow automation tool that is "fair-code" licensed. If you host it yourself, it’s free forever. I host it on a small VPS (Virtual Private Server) that costs about $5/month, but you can also run it locally on an old laptop or a Raspberry Pi for absolute zero cost.

The key advantage? You get unlimited workflows. No "tasks" to count. No per-step fees.

### The Setup: Step-by-Step

#### 1. Install n8n
I installed n8n using Docker. This is the cleanest way to run it. If you don’t have Docker, you can install it via npm (`npm install n8n -g`), but Docker keeps your system tidy.

```bash
docker run -it --rm --name n8n -p 5678:5678 -v ~/.n8n:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

Once running, open `http://localhost:5678` in your browser. You’ll create an admin account and you’re ready to go.

#### 2. Connect Your Data Sources
I connected two nodes:
- **Gmail Node**: To read emails with specific subjects (e.g., "Invoice Attached").
- **Google Sheets Node**: To write the extracted data into a master spreadsheet.

#### 3. Build the Workflow
1. **Trigger**: Use the Gmail node to watch for new emails. Set a filter to only trigger on emails with attachments.
2. **Extract Data**: Use the "PDF Extract" node (built into n8n) to pull text from the attachment.
3. **Parse Data**: Use a "Code" node (JavaScript) to split the extracted text into structured fields (e.g., Date, Amount, Vendor).
4. **Write to Sheets**: Use the Google Sheets node to append a new row with the parsed data.

### The Honest Trade-Off: Maintenance

The trade-off with zero-cost automation is **maintenance**. When you use Zapier, Zapier handles server updates, API changes, and uptime. When you self-host n8n, *you* are the server.

If n8n releases a security update, you need to pull the new Docker image. If Google changes its API, you need to update your credentials. It’s not hard, but it requires attention. I spend about 15 minutes a month checking for updates. If you hate touching your tech stack, this might feel like a burden. But for the price? It’s worth it.

### Tools You’ll Need

- **n8n**: [https://n8n.io](https://n8n.io) (Self-hosted version)
- **Docker**: For easy installation
- **Google Sheets API**: For data storage
- **Gmail API**: For email triggering

### Why This Works for Evergreen Content

This system doesn’t care if it’s January or December. It doesn’t care if there’s a new trending app. It just works. Every time an email arrives, the data is captured. No human intervention needed.

If you’re looking to automate your business without paying per task, start with n8n. It’s powerful, flexible, and truly free if you’re willing to host it yourself.

### Final Thoughts

Zero-cost automation isn’t about finding a magic button. It’s about building a system that works for you, not against you. With n8n, you get the power of enterprise automation without the enterprise price tag. The only cost is your time to set it up and maintain it. But once it’s running, it runs itself.

Try it out. You might be surprised how much time you reclaim.
