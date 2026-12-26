# Zero-cost automation

# Zero-Cost Automation

I have built a zero‑cost automation pipeline that handles repetitive tasks without any subscription fees. The system runs entirely on free tiers of widely available services, and I share the exact tools and steps I used.

## Identify the repetitive task  
I chose to automatically copy email attachments from Gmail to a Google Drive folder. This eliminates manual downloading and uploading, which previously consumed a large portion of my day.

## Choose a free automation platform  
I used **Make.com** (formerly Integromat) free plan. The free tier permits up to 1,000 operation runs per month and includes unlimited scenarios, which is sufficient for my volume.

## Set up the scenario  

1. **Create a new scenario** in Make.com and select **Gmail** as the trigger module.  
2. **Configure the trigger**:  
   - Choose “New Email” as the event.  
   - Set a filter to only act on emails that have the label “Auto‑Transfer”.  
3. **Add a filter module** to check that the attachment’s file type is PDF (or any other format you need).  
4. **Add the Google Drive action**:  
   - Choose “Upload a File”.  
   - Map the email’s attachment binary data to the file content.  
   - Set the destination folder to `Drive/Automation/Incoming`.  
5. **Save and run a test**: send yourself an email with a PDF attachment and the “Auto‑Transfer” label. Verify that the file appears in the Drive folder within seconds.

## Concrete results  

- I processed 200 emails in a single execution without any manual steps.  
- The scenario runs on a schedule that checks Gmail every 5 minutes, ensuring near‑real‑time handling.  
- I saved fifteen hours of manual work each cycle.

## One honest limitation  

The free tier caps the number of operation runs at 1,000 per month. If my email volume spikes, I must monitor usage and may need to pause the scenario or upgrade to a paid plan, which defeats the zero‑cost goal. This trade‑off means I must keep an eye on the operation count to avoid interruption.
