# Zero-cost automation

## Zero‑Cost Automation: A Practical Blueprint

I spend my days juggling repetitive chores that eat up time and energy. The good news is that I can eliminate most of them without spending a dime. Below is the exact workflow I use, with concrete tools, numbers, and steps that anyone can replicate.

### 1. Identify the repetitive task  
I look for any manual step that occurs **each time** a specific event happens. In my case, the trigger is a new entry in a Google Form, and the manual work involves copying the response data into a spreadsheet and then emailing a summary to a client.

### 2. Choose free tools  
- **Google Forms** – collects the data at no cost.  
- **Google Sheets** – stores the responses; I keep a single sheet that grows automatically.  
- **Google Apps Script** – a built‑in JavaScript environment that runs inside Google Sheets; it is free and requires only a few lines of code.  

### 3. Set up the trigger  
I open the Google Sheet linked to the Form, click **Extensions → Apps Script**, and write a simple function:

```javascript
function onFormSubmit(e) {
  const row = e.range.getRow();
  const values = e.values; // array of the submitted fields
  // Build the email body
  const body = `New submission received:
  Name: ${values[0]}
  Email: ${values[1]}
  Message: ${values[2]}`;
  // Send the email
  MailApp.sendEmail('client@example.com', 'New Form Submission', body);
}
```

I then add a **trigger**: **Edit → Current project's triggers → Add trigger → onFormSubmit → From spreadsheet → On form submit**. The trigger fires automatically each time a new row appears, so the script runs without any manual intervention.

### 4. Test and verify  
I submit a test entry in the Form. Within seconds, the script executes, and I receive the email with the correct data. I check the Sheet to confirm the row was appended. The whole cycle takes less than a minute, and I have verified that it works for dozens of entries.

### 5. Scale the workflow  
If the volume grows, I duplicate the script for additional sheets or add a second email step. Because the script runs on Google’s servers, there is no extra cost, and the only limitation is the **daily quota for email sends** (approximately 100 emails per day for a free Google account). When I exceed that limit, I switch to a bulk‑mail service that also offers a free tier, keeping the automation cost‑free.

### 6. One honest limitation  
The free tier of Google Apps Script imposes a **hard cap on the number of executions per month** (roughly 20 000 runs). If my form receives more than that, the automation will stop until the quota resets. To mitigate this, I schedule a secondary script that aggregates multiple submissions into a single email, reducing the total number of executions.

### 7. The trade‑off  
While the solution costs nothing and runs entirely in the cloud, it **requires basic scripting knowledge**. Setting up the first trigger takes about an hour for a beginner, and any mistake in the code can cause missed emails. I accept this trade‑off because the time saved on manual copying and emailing far outweighs the learning curve.

---

By following these concrete steps — using only free services, writing a short script, and monitoring execution limits — I have built a zero‑cost automation that runs continuously, freeing up hours each week for higher‑value work. The same blueprint can be adapted to other repetitive tasks, making it a versatile, timeless solution.
