# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work Without Replacing Myself

I landed a $1,200 project to scrape and categorize 5,000 product listings from a directory site. In the past, that would have taken me two days of copying, pasting, and cleaning spreadsheets. This time, I instructed an agent to browse the pages, extract the fields, and write the rows to a CSV while I fixed my coffee. I reviewed the output, sent the file, and billed the full amount.

That is the difference between freelancing with AI agents and freelancing without them. The agent does the labor; I do the scoping, the verification, and the billing.

## What I delegate to agents

I split freelance work into three buckets: execution, judgment, and relationship management. Agents handle execution. I handle the rest.

Specifically, I assign agents:

- Browser-based data collection from public pages and directories
- Boilerplate code generation for small scripts, scrapers, and data transforms
- Turning rough client briefs into structured task lists and file structures
- First-pass formatting of raw text into tables, JSON, or CSV

I do not let agents talk to clients, set prices, or sign off on final deliverables. Those are judgment and relationship tasks, and clients pay me for them.

## My stack

I run three layers in my workflow:

1. **A browser agent** that navigates sites, clicks through pagination, and extracts visible text into structured records.
2. **A code agent** that writes and executes small Python or JavaScript scripts to clean, merge, or validate the data the browser agent collects.
3. **A task orchestrator** that chains the two together so one output feeds the next step without me copying and pasting between windows.

I do not rely on a single magic button. I treat the agent like a junior subcontractor: fast, cheap, and needing clear instructions.

## A typical project, step by step

Here is the exact flow I use for a data collection job:

**Step 1: Scope the edges.**  
I ask the client for three example URLs, the exact fields they need, and how they want the final file formatted. I write this down in a plain text brief. If the site requires login or has aggressive bot protection, I decline or quote a higher manual rate.

**Step 2: Write the agent instructions.**  
I give the browser agent a starting URL, a list of selectors or patterns to look for, and a stop condition—for example, "stop after page 50" or "stop when no next button exists." I set a concurrency limit of two simultaneous browser sessions so I do not get rate-limited.

**Step 3: Run a pilot on 25 records.**  
I never run an agent on 5,000 records without testing it on 25 first. I check the output against the source pages manually. If the agent missed a field or merged two columns, I adjust the selectors and run the pilot again.

**Step 4: Execute and monitor.**  
I launch the full job and check the logs every 30 minutes. If an agent gets stuck on a CAPTCHA or a layout change, I pause it, fix the instruction, and resume from the last successful record.

**Step 5: Clean with a script.**  
I hand the raw export to the code agent with a simple instruction: remove duplicates, standardize date formats, and flag rows with missing values. I review the flagged rows myself.

**Step 6: Deliver and invoice.**  
I send the cleaned file plus a one-page note explaining what was automated and where manual spot-checks happened. I invoice for the agreed project rate, not for the hours the agent saved me.

## Numbers that matter
