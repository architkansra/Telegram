# Zero-cost automation

# Zero-Cost Automation: My Daily Workflow Without Spending a Dime

I automate three core tasks daily using only free tools, saving me 2+ hours weekly. Here’s exactly how I do it without paying a cent:

**1. Email Attachment Backup to Google Drive**  
I use Google Apps Script (free with my Google account) to auto-save attachments from new emails. The script runs when an email with an attachment arrives in my inbox.  
- **Steps**:  
  1. Open Google Apps Script → Create new project  
  2. Paste this code:  
     ```javascript
     function onInstall(e) {
       GmailApp.search('has:attachment').forEach(function(msg) {
         msg.getAttachments().forEach(function(att) {
           DriveApp.createFile(att.getName(), att.getAs('application/octet-stream'));
         });
       });
     }
     ```  
  3. Save → Trigger `onInstall` → Allow permissions.  
- **Result**: Every attachment (PDFs, images, etc.) instantly appears in my Google Drive "Email Backups" folder. No manual work.  

**2. Social Media Scheduling via Buffer Free Tier**  
Buffer’s free plan (10 scheduled posts/month) handles my Twitter and LinkedIn content.  
- **Steps**:  
  1. Connect Twitter/LinkedIn to Buffer (free account)  
  2. Save 5 posts at once in the "Queue" tab  
  3. Set publishing times (e.g., "9 AM EST") → Buffer auto-posts.  
- **Result**: I batch-create content on Sundays, then forget it. My feed stays active without daily logins.  

**3. Expense Tracking with Google Sheets**  
I log business expenses via a free Google Sheet that auto-calculates totals.  
- **Steps**:  
  1. Create sheet with columns: Date, Vendor, Amount, Category  
  2. Add this formula in cell B10: `=SUM(C2:C9)`  
  3. Use Google Forms (free) for mobile logging → auto-populates the sheet.  
- **Result**: Every receipt photo sent to my phone instantly updates my expense total. No spreadsheets to open.  

**The Honest Trade-Off**  
Buffer’s free tier limits me to 10 scheduled posts/month. I work around this by:  
- Scheduling posts in batches (5 on Sunday, 5 on Wednesday)  
- Using Twitter’s native scheduler for urgent posts (free)  
- Accepting that I can’t automate *all* social posts (only 10/month)  

This setup costs $0, requires 15 minutes to configure, and runs entirely on free services. The only limitation? Buffer’s post cap forces me to plan ahead—but that’s better than paying for a tool I don’t need.  

*No subscriptions. No trial periods. Just pure, zero-cost automation that works while I sleep.*
