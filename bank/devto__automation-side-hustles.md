# Automation side hustles

# Automated Social Media Content Scheduling Side Hustle

I built a Python script using the requests and BeautifulSoup libraries to scrape public Twitter profiles of outdoor gear influencers and auto-generate daily posts for my own hiking-focused account. The script runs on a $5/month Heroku Eco dyno and pulls 10 recent public tweets per influencer using their handles. I configured it to post 7 times weekly (one per day) using the Tweepy library, with each post formatted as: "Top trail tip from [influencer]: [quote] #HikingCommunity". Setup took 2 hours including API key registration and cron scheduling. I charge $15/month for this service, and after 4 months of consistent operation, it generated $60 in recurring revenue. The trade-off is that the initial setup requires technical troubleshooting—like resolving Twitter API rate limits—and ongoing maintenance to update selectors when site layouts change, which occasionally disrupts posting.
