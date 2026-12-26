# Zero-cost automation

# Zero-Cost Automation: A Hands-On Guide

I’ve built several zero‑cost automation pipelines that run entirely on free tiers. Below is a step‑by‑step walkthrough using tools that require no subscription fees and can be assembled in under an hour.

## 1. Define the Trigger

Pick a simple, repeatable event that can be monitored for free.

- **Google Sheets** – add a new row when a form is submitted or when a value changes.
- **GitHub** – a new issue comment, a push to a specific branch, or a release.
- **Webhooks** – a POST request from any service that offers a free webhook endpoint.

*Example*: I trigger the workflow when a new row appears in a Google Sheet called “Leads”. The sheet has columns for *Name*, *Email*, and *Source*.

## 2. Choose a Free Automation Engine

| Engine | Free Tier Limits | Why I Use It |
|--------|------------------|--------------|
| **n8n** (self‑hosted) | Unlimited workflows, 1 000 executions/month on the hosted free plan | Open source, runs on a cheap VPS or locally, supports HTTP requests, Google Sheets, and more |
| **Zapier** | 100 tasks/month | No setup required, but limited to 100 runs |
| **IFTTT** | 3 applets, 15 minute check interval | Very simple, but fewer app integrations |

I opted for **n8n** because it gives me full control and unlimited runs on a personal server. The only cost is the tiny VPS (often free on tier‑1 cloud providers) or a local machine.

## 3. Set Up the Workflow in n8n

1. **Install n8n**  
   ```bash
   docker run -p 5678:5678 n8nio/n8n
   ```
   The service becomes reachable at `http://localhost:5678`.

2. **Add a Google Sheets Trigger**  
   - Click “+” → “Google Sheets” → “Watch Rows”.  
   - Connect your Google account (OAuth).  
   - Select the spreadsheet and worksheet.  
   - Set the trigger to fire on “Added Row”.

3. **Add a Google Mail Action**  
   - Click “+” → “Google Mail” → “Send Email”.  
   - Map fields:  
     - *To*: `{{$json[\"Email\"]}}`  
     - *Subject*: `"New Lead from {{$json[\"Source\"]}}" `  
     - *Body*: `"Name: {{$json[\"Name\"]}}\nEmail: {{$json[\"Email\"]}}\nSource: {{$json[\"Source\"]}}"`  

4. **Optional – Log to a Free Logging Service**  
   - Use the “Webhook” node to POST a JSON payload to a free Logpush endpoint (e.g., a free Google Cloud Logging sink).  

5. **Save and Activate**  
   - Click “Save Workflow”, give it a name, then toggle “Active”.

## 4. Test the Flow

- Submit a test row in the Google Sheet.  
- Within seconds, you should receive an email with the lead details.  
- Verify the log entry appears in your chosen logging service.

## 5. Concrete Numbers & Tools Used

- **n8n**: 1 000 free executions per month, 0 $ cost.  
- **Google Sheets**: Unlimited rows for personal use, no charge.  
- **Google Mail**: 1 500 free emails per day per account (more than enough for lead notifications).  
- **VPS**: A $5/month plan on a low‑tier provider (optional; can run locally for $0).  

## 6. One Honest Limitation

The free tier of n8n caps workflow executions at 1 000 per month. If you anticipate more than that, you’ll need to either self‑host on a machine with no limits or split the process into multiple smaller workflows. This trade‑off means you must monitor usage to avoid sudden pauses.

## 7. Recap of Steps

1. Identify a free, repeatable trigger (Google Sheets, GitHub, webhook).  
2. Deploy n8n on a free or low‑cost host.  
3. Connect the trigger and the desired action (email, Slack, log).  
4. Map data fields accurately.  
5. Test, activate, and monitor execution count.

By following these concrete steps, you can create a fully automated, zero‑cost system that runs indefinitely without any paid subscription. The only constraint is the monthly execution ceiling, which you can manage by scaling the workflow or using a self‑hosted instance.
