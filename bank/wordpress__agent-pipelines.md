# Agent pipelines

# Building Reliable Agent Pipelines: A Practitioner's Guide

When I first started automating workflows, I built everything in one massive script. It worked for a while, then became impossible to maintain. That's when I learned to break systems into modular agent pipelines—specialized components that pass work between each other cleanly.

## What Makes a Pipeline Work

A good agent pipeline has three core elements: single-purpose agents, clear handoff protocols, and observable state. Each agent handles one type of task. One fetches data, another processes it, a third writes results. They don't do everything themselves—they know their boundaries.

I use JSON files as my default handoff format. When the fetcher agent finishes, it drops a JSON file in a specific folder. The processor watches for that file, runs its logic, drops another JSON file. Simple, but effective.

## Building Your First Pipeline

Start with a concrete example. Let's say you're processing customer support tickets.

**Agent 1: Ticket Fetcher**
- Monitors your support inbox via API
- Downloads new tickets as JSON
- Stores them in `/inbox/new_tickets/`

**Agent 2: Categorizer**
- Reads JSON files from `/inbox/new_tickets/`
- Uses keyword matching to assign categories
- Moves files to `/processed/tickets/category_name/`

**Agent 3: Response Generator**
- Reads categorized tickets
- Pulls template responses based on category
- Writes responses to `/responses/pending/`

I built exactly this pipeline for a client handling 500+ support tickets monthly. The key was making each agent restartable—if the categorizer crashed, it could pick up where it left off.

## Managing State Without Complexity

Early on, I tried database-heavy solutions. Too much overhead. Now I use a hybrid approach: JSON files for data transfer, simple SQLite databases for state tracking.

Each agent maintains a small SQLite table logging what it's processed. Primary key: the unique ID from the source system. This prevents duplicate work when agents restart.

For the ticket pipeline, I track three states: `fetched`, `categorized`, `responded`. Each agent checks this table before processing. If an ID exists, skip it. This single check eliminated duplicates completely.

## Error Handling That Actually Works

My first pipeline failures were silent. Agents would crash, and no one noticed for days. Now I implement three error layers.

**Layer 1: Individual Task Retries**
Each agent retries failed tasks three times with exponential backoff. Database connection fails? Wait 5 seconds, try again. Still failing? Wait 15 seconds, try again.

**Layer 2: Dead Letter Queue**
After three failures, move the task to a `dlq` folder. Name it descriptively: `ticket_12345_categorizer_failed.json`. This makes debugging straightforward.

**Layer 3: Alert Thresholds**
If the DLQ grows beyond 10 items in an hour, send an alert. I use Slack webhooks for this—simple HTTP POST with the file count.

## Monitoring Without Overengineering

I initially built elaborate dashboard systems. Most of the time, basic visibility suffices.

Each agent logs to a single file: `agent_name.log`. Format: `timestamp|level|message|metadata`. When something goes wrong, I grep through logs.

For ongoing health, I check three metrics:
1. Queue depth (how many items waiting)
2. Processing rate (items per minute)
3. Error rate (failures per hour)

I wrote a simple bash script that checks these every 15 minutes and emails me if thresholds are crossed. It's not pretty, but it's reliable.

## Deployment Simplicity

My production pipelines run as systemd services on Ubuntu servers. Each service file is nearly identical:

```
[Unit]
Description=Categorizer Agent
After=network.target

[Service]
Type=simple
User=agent
WorkingDirectory=/opt/pipelines/tickets
ExecStart=/usr/bin/python3 categorizer.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

This gives me start/stop/restart capability through standard OS tools. No container orchestration needed for most use cases.

## The Trade-Off You Need to Accept

Here's what I've learned the hard way: pipeline reliability requires you to handle partial failure states. Your system will crash. Networks will fail. APIs will return unexpected data.

The trade-off is upfront complexity for long-term reliability. You could build a simpler system that works perfectly until it doesn't. Or you could build a resilient pipeline that degrades gracefully when things go wrong.

I've chosen the resilient path every time since. It means writing more careful code, but it also means sleeping better at night.

## Getting Started Today

Pick one repetitive workflow in your daily work. Break it into 2-3 distinct steps. Build one agent per step using the patterns above. Test it with a dozen real items. Then trust it with hundreds.

The pipeline approach scales because each component stays simple. Your complexity grows linearly with features, not exponentially with integration points.

I've maintained pipelines running continuously for over two years. They process millions of items. The architecture hasn't changed—only the data flowing through it. That's the power of a well-built agent pipeline system.
