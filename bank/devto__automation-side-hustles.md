# Automation side hustles

# Building an Automation Side Hustle That Actually Runs Without You

Most developer tutorials on "passive income" describe projects that are either unviable toy apps or covert full-time jobs. If you launch a complex web application with a dynamic frontend, support tickets and user onboarding will consume your evenings.

The only side projects I have maintained over long stretches without burning out are headless automation services. These are background pipelines that solve a narrow, high-value data problem for a specific group of business customers, billed on a recurring basis.

Here is the architectural pattern, operating stack, and economics of building an automation service that generates consistent revenue while requiring less than two hours of maintenance a month.

---

## The Core Concept: Automated Differential Reporting

Businesses pay for information asymmetry and time savings. They do not care about your UI framework; they care about receiving filtered, structured data when something important changes.

The most resilient model I run is a **Differential Monitor**. 

Instead of building a dashboard that users must log into, the system works like this:
1. Polls a set of semi-structured public data sources (court filings, local government zoning boards, specialized auction directories, or supplier inventories).
2. Normalizes the data into a relational schema.
3. Computes the diff against the previous day's snapshot.
4. Dispatches personalized email alerts or webhook payloads to paying subscribers whenever criteria match.

A subscriber pays $35 to $99 per month simply to get a clean email at 7:00 AM saying: *"Three new permits matching your keywords were filed in your district yesterday."*

---

## The Tech Stack

Keep the operational surface area as small as possible. Every moving part is a liability that can wake you up at night.

* **Language:** Python. The ecosystem for scraping, parsing, and data manipulation (Pandas, BeautifulSoup, Playwright) is unmatched.
* **Database:** SQLite with Litestream for continuous streaming replication to an S3-compatible bucket. This removes the cost and connection-pooling headaches of running a managed PostgreSQL instance.
* **Worker Execution:** A single small virtual private server (VPS) running Docker containers managed by standard cron jobs. Avoid complex container orchestrators unless your job queues truly
