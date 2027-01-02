# Agent pipelines

# Building Agent Pipelines for Hands-Off Online Earnings

I run agent pipelines to generate and publish content that earns affiliate commissions without me touching each post. A pipeline is not one prompt; it is a sequence of specialized agents that hand work to each other like an assembly line. One agent qualifies a topic, another researches it, a third writes the draft, and a fourth publishes it to WordPress with tracking links already embedded.

My stack is n8n for orchestration, OpenAI GPT-4o-mini for the worker agents, Pinecone for context memory, the WordPress REST API for publishing, and Google Sheets as the job queue. Each full run costs about $0.08 in API tokens and takes roughly 90 seconds from keyword to live post. I run around 40 posts per week across three niche sites.

Here is the pipeline I use, step by step.

**Step 1: Intake agent**  
A webhook receives a keyword from the Google Sheet. The intake agent checks the keyword against a blocklist of oversaturated terms and assigns a buyer-intent score from 1 to 10. Anything below 6 gets rejected and logged. This prevents the pipeline from wasting tokens on informational queries that rarely convert.

**Step 2: Research agent**  
Approved keywords move to the research agent. It pulls the top five competing pages through the Serper API, extracts their heading structures and FAQ blocks, and stores the summary in Pinecone so the writer agent has context without scraping live pages on every run.

**Step 3: Writing agent**  
The writer agent receives the research summary and produces a 1,200-word article with a specific outline: introduction, three comparison sections, a verdict box, and a FAQ. It inserts affiliate placeholder links where product mentions occur. I use a strict system prompt that forbids fabricating prices or specifications.

**Step 4: Publishing agent**  
The publishing agent pushes the draft to WordPress via the REST API, sets the category and tags, generates a featured image URL from a template service, and schedules the post. It also writes the post URL and affiliate IDs back to the Google Sheet so earnings can be matched later.

**Step 5: Verification agent**  
A final agent checks the live post for broken links and missing meta descriptions. If it finds an error, it flags the row in the sheet for manual review. Otherwise, the pipeline marks the job complete.

One honest limitation: because the writer agent works from cached search results, it can miss brand-new product launches or price changes. I accept that trade-off in exchange for speed, and I manually audit the top-earning pages once a month to update stale links.

The result is a repeatable system: input a keyword, wait ninety seconds, and have a monetized post on the site. The pipeline does not replace editorial judgment, but it removes the manual production work that used to eat most of my week.
