# Automation side hustles

# Automation Side Hustles: Building Passive Income Without the Hype

I built a price comparison API for e-commerce products as a side hustle. The core idea was simple: e-commerce store owners need to track competitor prices, but existing tools are either too expensive or overly complex for small businesses. I created a lightweight service that takes a product URL and returns prices from three major sites (Amazon, eBay, and Walmart) in JSON format.

My setup used Python with Flask for the API layer, BeautifulSoup for web scraping, and AWS Lambda for deployment. I started by writing a scraper that extracted prices from each site's product page. For Amazon, I targeted the "price" class in the HTML; for eBay, I used the "pricenew" class; and for Walmart, I found the "price" element within the product details. The scraper handled 500 requests per day on AWS Lambda's free tier, keeping costs near zero.

To monetize, I integrated Stripe for payments and created a simple dashboard showing request usage. I manually reached out to 50 e-commerce store owners via LinkedIn, offering a free trial. Within two weeks, 15 store owners signed up for the $5 monthly plan, which covered 100 requests. The API now handles 300 requests daily, generating $75 in monthly recurring revenue.

The biggest limitation is maintenance: when a site updates its HTML structure (like Amazon changing its product page layout), my scraper breaks. This requires weekly manual checks and code adjustments, eating into potential passive income. I've automated some checks with a simple script that alerts me via email when scrapes fail, but the core issue remains. Despite this, the hustle requires under 5 hours weekly to maintain, making it sustainable as a side project.
