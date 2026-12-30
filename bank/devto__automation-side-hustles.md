# Automation side hustles

# Automation Side Hustles  

I built my automation side hustle by linking three core services into a single, self‑sustaining pipeline. The workflow begins with a Google Form that captures client requests. When a new response is submitted, Make (formerly Integromat) triggers a Python script hosted on GitHub Actions. The script uses BeautifulSoup to scrape the latest freelance listings from a public job board, matches the keywords from the form, and creates a new row in an Airtable base.  

From Airtable, a Zapier zap automatically sends a personalized email through Gmail, attaches a PDF proposal generated with Google Docs API, and updates a Notion dashboard that tracks project stages. When the client confirms, a Stripe webhook adds the payment to a dedicated spreadsheet in Google Sheets, which feeds a simple formula that calculates my recurring revenue. In the past 12 months this system has generated $500 in consistent income with minimal manual intervention.  

**Key tools and steps**  
1. Google Form – collects client intent.  
2. Make – orchestrates the trigger and runs the Python scraper.  
3. Python (BeautifulSoup) – extracts job titles, descriptions, and URLs.  
4. GitHub Actions – schedules the scraper to run every 24 hours.  
5. Airtable – stores structured data and provides an API for Zapier.  
6. Zapier – connects Airtable to Gmail and Notion, handles email templates.  
7. Notion – visual pipeline view for myself and any future collaborators.  
8. Stripe – processes payments; webhook updates the revenue spreadsheet.  
9. Google Sheets – consolidates payment data and runs the revenue formula.  

**One honest limitation**  
The biggest trade‑off is maintenance: if the job board changes its HTML structure, the BeautifulSoup script breaks and stops collecting listings until I update the selectors. This requires occasional manual debugging, which temporarily reduces automation efficiency.  

Overall, the system demonstrates that a modest amount of coding combined with no‑code automation platforms can create a reliable side income stream that runs continuously without daily oversight.
