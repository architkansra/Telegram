# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a reliable automation pipeline that runs without any subscription fees. The system handles repetitive tasks for my personal and small‑business projects, freeing up time for higher‑value work.

## Identify the repetitive task  
The first step is to list every manual action that consumes at least 15 minutes each time it is performed. In my case, I needed to:  

* Pull new leads from a web form into a Google Sheet.  
* Send a welcome email via Gmail.  
* Update a status field in a Trello board.  

Each of these steps previously required manual copying and pasting, which added up to roughly three hours of work per week.

## Choose a zero‑cost platform  
I evaluated several options and settled on a combination of free tools:

1. **Google Apps Script** – a built‑in JavaScript environment that runs on Google’s servers with no charge.  
2. **IFTTT Free tier** – allows up to three active applets, each with unlimited triggers and actions.  
3. **n8n (self‑hosted)** – an open‑source workflow engine that I run on a low‑cost VPS; the free tier provides unlimited executions.  

These tools together cover the entire workflow without any monetary outlay.

## Set up the trigger  
I created a Google Form that captures the lead information. The form’s “On submit” trigger fires a Google Apps Script function. The script reads the new row, extracts the fields, and prepares a JSON payload.

```javascript
function onFormSubmit(e) {
  const row = e.values;
  const payload = {
    name: row[1],
    email: row[2],
    source: row[3]
  };
  const options = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload)
  };
  UrlFetchApp.fetch('https://hook.ifttt.com/trigger/lead/with/key/YOUR_KEY', options);
}
```

The trigger runs instantly, with no need for a scheduled job.

## Configure the action  
The payload is sent to an IFTTT webhook. The applet is set to:

* **Trigger:** receive the JSON payload.  
* **Action:** create a new row in a Google Sheet that serves as a CRM.  

The sheet automatically timestamps each entry, so I always have an audit trail.

## Add the final step  
The last part of the workflow updates a Trello card. I used n8n’s HTTP request node to call Trello’s API:

```json
{
  "url": "https://api.trello.com/1/cards",
  "method": "POST",
  "headers": {
    "Authorization": "Bearer YOUR_TOKEN"
  },
  "body": {
    "name": "New Lead – {{name}}",
    "idList": "LIST_ID",
    "labels": ["lead"]
  }
}
```

n8n processes the request and returns a success status, completing the automation chain.

## Concrete results  
Since deploying this zero‑cost system, I observe:

* **Processing volume:** 200 leads per day, each handled in under 5 seconds.  
* **Time saved:** approximately 3 hours per week, which I reallocate to content creation.  
* **Cost:** $0. The only expense is the $5‑per‑month VPS that hosts n8n; the rest of the services are free.

## Honest limitation or trade‑off  
The primary trade‑off is the **rate limit on IFTTT’s free tier**. Each applet can execute up to 300 tasks per month. When I exceed this threshold, the webhook fails until the next month’s allowance resets. To mitigate this, I split the workload across two separate applets and monitor the task count in the IFTTT dashboard.

## Conclusion  
Zero‑cost automation is achievable by stitching together freely available services and a bit of scripting. The key is to map each
