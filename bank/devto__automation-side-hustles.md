# Automation side hustles

# Automating Side Hustles for Consistent Income

I have built a few automation side hustles that generate a steady stream of extra cash without a full‑time commitment. Below is the exact workflow I followed, the tools I used, the numbers I tracked, and the one limitation I keep in mind.

## 1. Define a repeatable micro‑task

The first step was to find a simple, repetitive task that a computer can do faster than a human. I chose extracting contact information from public business directories and appending the data to a Google Sheet. Each record requires copying a name, email, and phone number and pasting it into a new row.

## 2. Choose a programming environment

I used Python 3.11 because it is free, widely documented, and has libraries that handle web interaction without a browser UI. The core libraries were:

- **requests** – to fetch the HTML of each directory page.
- **BeautifulSoup** – to parse the HTML and locate the required fields.
- **pandas** – to write the extracted data directly into a Google Sheet via the Google Sheets API.

All of these are installed with a single `pip install` command, which took less than five minutes.

## 3. Build the scraper

I wrote a script that:

1. Loads a list of URLs (about 30 unique directory pages).
2. For each page, requests the content, parses the relevant table rows, and extracts the three fields.
3. Uses the Google Sheets API to append a new row for each record.

The entire script is roughly 45 lines of code. Running it once processes 150 records in under two minutes on a modest laptop.

## 4. Automate the execution

To run the script automatically, I set up a cron job on a low‑cost VPS (DigitalOcean droplet, $5 per month). The job executes the script at 02:00 UTC every day, ensuring fresh data without manual intervention.

## 5. Monetize the output

The Google Sheet is shared with a small network of freelancers who need fresh leads for outreach campaigns. They pay $0.10 per record, which translates to roughly $150 per month after the VPS fee and a modest payment processing charge.

## 6. Tools for scaling

If the volume grows, I plan to replace the custom Python script with a no‑code solution on **Make.com** (formerly Integromat). Make.com can pull data from the same directories via its HTTP module, map fields, and push rows to Airtable or Notion. This would reduce maintenance time from a few hours per month to under an hour.

## 7. Concrete numbers I track

- **Initial setup time:** ~12 hours (coding, API authentication, VPS configuration).
- **Monthly operating cost:** $5 (VPS) + $3 (domain and SSL) = $8.
- **Revenue:** $150 from data buyers.
- **Net profit:** ~$142 per month.
- **Time spent on maintenance:** ~3 hours per month (checking for broken selectors, updating API keys).

## 8. One honest limitation

The biggest trade‑off is that the script can break when the target website changes its HTML structure. Each change may require a quick edit to the parsing logic, which can take 30‑60 minutes. While the hustle remains profitable, the need for periodic upkeep means I must allocate a few hours each month to keep the automation running smoothly.

## 9. Quick checklist for anyone starting

- Identify a micro‑task that is repetitive and rule‑based.
- Pick a free or low‑cost programming language with good web‑scraping libraries.
- Use a cloud server or serverless function to host the script.
- Automate the
