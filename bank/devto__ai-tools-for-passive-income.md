# AI tools for passive income

# AI Tools for Passive Income

I have built several passive income streams by combining AI services with simple automation workflows. The common thread is a clear, repeatable process that runs without constant manual oversight.

**Automated content generation**  
I use LangChain to chain together a prompt template and an OpenAI API call. The prompt asks the model to produce a 600‑word SEO‑optimized article on a niche keyword. I store the prompt in a JSON file and let a GitHub Action trigger the script once per day. The script calls the `gpt-3.5-turbo` model, which costs roughly $0.02 per 1,000 tokens. A typical article uses about 15,000 tokens, so the daily cost is about $0.30, or $9 per month. I publish the article to a static site hosted on Netlify, which pulls the latest markdown file from a Git repository. In the past month, each article has earned an average of $2 through affiliate links, yielding a net profit of roughly $1.70 per post after API fees.

**Micro‑SaaS on serverless platforms**  
For a second stream, I created a small web service that converts images to text using the OpenAI vision endpoint. The service is deployed on AWS Lambda with a DynamoDB table for state. A scheduled CloudWatch event invokes the Lambda every 12 hours, processes new images uploaded to an S3 bucket, and stores the extracted text in a Notion database via the Notion API. The Notion pages are then monetized through a subscription model using Stripe Checkout. The Lambda execution costs $0.00001667 per 100 ms, and with an average runtime of 500 ms per image, the monthly compute expense is under $2. The subscription price is $5 per month, and I typically have 30 active subscribers, generating $150 in revenue while keeping the operational cost minimal.

**Data‑driven insights**  
I also employ Pinecone for vector storage to power a recommendation engine. I ingest product descriptions into embeddings using the `text-embedding-ada-002` model, store the vectors in Pinecone, and build a simple Flask app that returns related items based on similarity search. The app runs on a low‑tier Heroku dyno, costing about $7 per month. By integrating an affiliate link for each recommended product, I earn a commission on each sale. With a modest traffic volume, the net monthly earnings from this component are roughly $30 after hosting fees.

**Toolchain summary**  
- **LangChain** for prompt management and chaining  
- **OpenAI API** (GPT‑3.5/4, vision) for content and image analysis  
- **GitHub Actions** for daily job scheduling  
- **Netlify** for static site deployment  
- **AWS Lambda** + **DynamoDB** for serverless processing  
- **Notion API** for content storage and presentation  
- **Stripe** for subscription handling  
- **Pinecone** for vector search  
- **Flask** on Heroku for the recommendation service  

**Limitation**  
The primary trade‑off is the need for ongoing quality control. AI‑generated text can contain factual errors or outdated terminology, which reduces credibility and can lead to lower conversion rates. I spend a few minutes each week reviewing the top‑performing posts and correcting any obvious mistakes, which slightly erodes the “hands‑off” promise but is necessary to maintain income stability.

By chaining these tools into a repeatable pipeline, I have created multiple revenue sources that require minimal day‑to‑day
