# Automation tips

# Automating the Boring Stuff: How I Let My Computer Do the Heavy Lifting

I used to spend about four hours a week manually copying data from PDF invoices into our accounting spreadsheet. It was tedious, prone to typos, and honestly, a bit soul-crushing. Last year, I decided to stop doing it myself. I built a simple automation pipeline that handles this task in under thirty seconds. Here is exactly how I did it, the tools I used, and one specific limitation I had to work around.

### The Goal
Extract line-item data from incoming PDF invoices and append it to a master Google Sheet, then send a confirmation email to the finance team.

### The Tools
I didn’t use a expensive enterprise suite. I used:
1.  **Make.com (formerly Integromat)**: For the workflow logic.
2.  **Google Drive**: As the storage bucket for incoming PDFs.
3.  **Google Sheets**: As the destination database.
4.  **PDF.co API**: For the actual text extraction from the PDFs.

### The Step-by-Step Build

**1. Set up the Trigger**
I created a Make.com scenario that monitors a specific Google Drive folder. The trigger is "Watch for new files." As soon as a PDF lands in that folder, the scenario wakes up. I set the filter to only trigger on files with the `.pdf` extension to avoid catching accidental screenshots or folders.

**2. Extract the Data**
This was the tricky part. PDFs are not structured data; they are visual layouts. I used the PDF.co API module in Make. I sent the file URL from Google Drive to the API. The API returns a JSON object with the extracted text.

*Tip:* I had to configure the API to use "Table Detection" mode because our invoices have a consistent grid structure. This allowed the API to recognize columns and rows, rather than just returning a block of text.

**3. Parse and Clean**
The raw output from PDF.co is messy. I added a "Router" in Make.com to handle errors. If the API fails to detect a table (which happens about 5% of the time due to poor scan quality), the scenario sends a notification to my Slack channel instead of crashing.

For successful extractions, I used a "Formatter" module to split the text by newlines and tabs, converting it into a format Google Sheets accepts. I mapped the fields manually:
*   Column A: Date
*   Column B: Vendor Name
*   Column C: Total Amount
*   Column D: Invoice Number

**4. Write to Google Sheets**
I used the "Add Row" module in Google Sheets. I mapped the parsed variables to the corresponding columns. This ensures that every new invoice gets a new row at the bottom of the master list, with timestamps automatically added by Google.

**5. Notify the Team**
Finally, I added a Gmail module to send a brief email to the finance team with the subject line "New Invoice Processed: [Invoice Number]." The body of the email includes a link to the specific row in the Google Sheet.

### The Honest Limitation

The biggest trade-off with this setup is **layout rigidity**. This automation works perfectly because our vendor invoices follow a strict template. If a vendor changes their layout—even slightly—the PDF.co API might misalign the columns, sending the "Total Amount" into the "Date" column.

I don’t have a perfect fix for this yet. I currently have to manually review the first invoice from any new vendor to adjust the field mapping in Make.com. It’s not fully hands-off, but it’s still a massive time saver compared to manual entry.

### Why This Matters

Automation isn’t about replacing humans; it’s about removing the friction from repetitive tasks. By automating this one process, I reclaimed four hours a week. I now spend that time analyzing the data in the sheet, rather than just entering it.

If you’re starting out, don’t try to automate your entire business. Pick one small, repetitive task that annoys you. Build a simple pipeline for it. Once you see it work, you’ll know exactly where to apply the next layer of automation.
