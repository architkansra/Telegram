# Zero-cost automation

# Zero-Cost Automation: Build Your Free Workflow Today

I've built multiple zero-cost automations that save me 5+ hours monthly, all using freely available tools. One of my most reliable setups automatically saves PDF attachments from Gmail to Google Drive - no coding, no paid subscriptions, and zero ongoing cost. Here's exactly how I do it:

**The Setup**  
I use Zapier's free tier (100 tasks/month) as the automation engine. When an email with "PDF" in the subject line arrives in Gmail, Zapier triggers a "Upload File" action to Google Drive. I configured it to save files to a folder named "/Automated PDFs" in my Drive, with filenames set to the email subject. Testing works perfectly: I sent myself a test email titled "Invoice PDF" with a 2MB attachment, and it appeared in Drive within 15 seconds.

**Concrete Steps**  
1. Sign up for free Zapier account (no credit card needed)  
2. Create new Zap with Gmail trigger: "New Email Matching Search"  
3. Set search criteria: `subject:("PDF" OR "pdf")`  
4. Add Google Drive action: "Upload File"  
5. Connect Google account (free) and specify folder path: `/Automated PDFs`  
6. Enable "Use Email Subject as Filename"  
7. Test with real email - no manual steps required after setup  

**The Honest Limitation**  
The free tier caps at 100 tasks monthly. Each email with an attachment counts as one task. Since I handle 5-8 PDF emails weekly, I stay safely under limit. But if you process 20+ attachments daily, you'll hit the cap within days. I monitor usage in Zapier's dashboard weekly and adjust my email filters to reduce unnecessary triggers - like excluding newsletters that use "PDF" in subject lines. This requires minor ongoing attention, but for light-to-moderate use, it's truly cost-free.

This works because Google Drive and Gmail are free tiered services with robust APIs. The only "cost" is your time to configure filters that match your actual needs. No platforms charge for basic automation - just require you to use their free tiers intelligently. I've maintained this workflow for 18 months without spending a cent, and it consistently handles my PDF filing needs. The trade-off is intentional: free tools force simplicity, which makes the automation sustainable long-term.
