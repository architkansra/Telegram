# Automation side hustles

# Automating Your Way to a Developer Side Hustle Income

I used to spend 10+ hours weekly on manual API testing for client projects. Now I automate that workflow with Python scripts and GitHub Actions, generating $500 monthly while I sleep. Here’s exactly how I built it:

**The Core Workflow**  
I created a reusable testing framework using:  
- `pytest` for test execution  
- `requests` library for API calls  
- GitHub Actions for scheduled runs (triggered every 24 hours)  
- Slack webhook for real-time failure alerts  

**Step-by-Step Implementation**  
1. **Isolate the pain point**: I tracked time spent on 3 repetitive tasks: test setup (3 hrs), data generation (2.5 hrs), and result validation (1.5 hrs) weekly  
2. **Build the script**: Wrote a 47-line Python file that:  
   - Pulls test data from a shared Google Sheet (using `gspread`)  
   - Executes API calls against a staging environment  
   - Validates responses against JSON schema (using `jsonschema`)  
   - Posts failures to Slack with diff highlights  
3. **Automate deployment**: Configured GitHub Actions with:  
   - Weekly cron schedule  
   - Environment variable secrets for credentials  
   - Automatic artifact storage for logs  

**Real Results**  
- Time saved: 10.5 hours/week → now 0.5 hours for monitoring  
- Income stream: $500/month from selling the framework to 2 junior devs via Gumroad (price: $250 one-time)  
- Tools cost: $0 (all open-source) + $5/month for Slack API  

**The Honest Trade-Off**  
This only works because I already had 2 years of API testing experience. New developers would need 3-4 weeks to build equivalent scripts, making the initial time investment higher than the first payout. But once the framework exists, it scales to multiple clients with minimal ongoing effort. The real win? It freed me to take on higher-value projects instead of grinding through repetitive work.  

*Note: I exclude client-specific details to protect confidentiality, but the framework structure works for any REST API testing scenario.*
