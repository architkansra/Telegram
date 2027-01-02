# Automation side hustles

# Automating My Side Hustle Income

When I first noticed my neighbor’s landscaping business struggling to keep up with client inquiries, I saw an opportunity. He’d spend hours every week manually checking property listings, compiling contact details, and sending follow-up emails. I decided to automate this process for him as a side hustle, and it’s become my most reliable income stream.

I started by identifying a public directory of property owners in our county. Using Python, I built a simple scraper with BeautifulSoup that extracted names, addresses, and phone numbers from the publicly accessible listings. The script ran nightly on a free-tier AWS Lambda function, costing just $0.50 monthly. Then, I connected it to a Mailchimp list using Zapier (free plan), which automatically sent a personalized introductory email to each new contact. The entire workflow took 15 hours to set up initially but now saves me 8 hours weekly—time I redirect to growing other micro-hustles.

The trade-off? My system only works for public data. I can’t access private databases or scrape sites with login walls, limiting my reach to about 30% of potential clients. But for the data I *can* legally gather, this model generates $200–$400 monthly with minimal ongoing effort. The real win? It’s completely passive once running, and the tools cost less than a coffee a week. I keep refining it quarterly—adding a simple filter to prioritize high-value properties—but the core automation remains unchanged. This isn’t a get-rich-quick scheme; it’s a steady, low-risk way to turn repetitive tasks into income that keeps working long after I’ve logged off.
