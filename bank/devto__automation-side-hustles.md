# Automation side hustles

# The Quiet Power of Automated Side Hustles

I built a side hustle that runs entirely on autopilot, generating recurring revenue while I sleep. The core of my system? A simple workflow that scrapes public business directory data, structures it into a weekly market intelligence report, and emails it to 200+ small business owners every Monday morning.

Here’s exactly how it works with tools I’ve used for over two years without failure:  
- **Data Source**: I use Python scripts (with Beautiful Soup) to extract business names, locations, and categories from publicly listed directories like Yelp and Yellow Pages. The script runs nightly on a $5/month AWS Lambda function.  
- **Processing**: Data flows into a Google Sheet via Make.com (formerly Integromat). I set up 12 custom formulas to clean and categorize entries—no manual sorting.  
- **Delivery**: Every Sunday at 8 PM, the sheet auto-generates a PDF report using a Google Docs template. A Zapier workflow then emails it to subscribers via Gmail, with a personalized note: "Your weekly local market snapshot is ready."  

The results are concrete:  
- **Time Saved**: 8 hours weekly previously spent on manual research. Now I only verify data once a month.  
- **Revenue**: 150 subscribers at $15/month = $2,250 monthly recurring revenue.  
- **Scalability**: Adding 50 more subscribers requires just 2 hours of setup—no new tools or complexity.  

My biggest limitation? The initial 3-week build phase. I invested 40 hours debugging API rate limits and formatting quirks in the directory sites. If a major directory changes its HTML structure (like Yelp did in 2021), the scraper breaks until I update the selectors. But this is predictable—it’s a one-time tax on building the system, not a recurring cost.  

This hustle works because it solves a universal pain point: small business owners lack time to monitor local market shifts. The automation removes their need for constant vigilance. No trends, no seasonal spikes—just steady value delivered on schedule. The tools (Python, Make, Google Workspace) are stable, free tiers cover my costs, and the model requires zero customer support beyond the initial email sequence.  

It’s not glamorous, but it’s mine. And that’s the quiet power of automation: building something that runs long after you’ve stopped thinking about it.
