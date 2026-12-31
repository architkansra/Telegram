# Freelancing with AI agents

# Freelancing with AI Agents: A Workflow That Actually Scales

I started outsourcing parts of my freelance work to AI agents after a client asked for 50 competitor summaries in three days. Doing it manually would have eaten my entire week and left me no time for billable development work. I built a simple agent pipeline that drafted the summaries, and I spent two hours reviewing and editing them instead of twenty. I charged the client a flat project fee, kept the margin, and repeated the process with the next client.

Here is how I run it, and where it breaks down.

## What I mean by an agent

An agent is not just a chatbot. It is a system that takes a goal, breaks it into subtasks, uses tools to complete them, and loops until the result meets a condition I set. For freelancing, that usually means: read input files, search or process data, generate a draft, check it against a rubric, and output a file or email.

## My stack

I use Python with LangGraph for orchestration, OpenAI’s API for reasoning, and Chroma as a local vector store for client context. For clients who do not want to touch code, I wrap the agent in a Streamlit interface so they can upload a CSV and download a finished document. My total monthly spend on API calls and vector storage runs between $40 and $90, depending on volume.

## The workflow I follow

### Step 1: Define the agent’s contract

Before I write code, I write a one-page contract for the agent. It includes:

- The exact input format (CSV, PDF, URL list)
- The output format (Markdown, JSON, Google Doc)
- A quality rubric (for example: “Each summary must name three competitors, include one pricing detail, and stay under 150 words”)
- The escalation rule (if confidence is below 80 percent, flag for human review)

This document becomes my system prompt and my evaluation criteria.

### Step 2: Build the task graph

I map the job as a graph, not a linear script. A typical freelance graph looks like this:

1. **Ingest** – load client files and split into records
2. **Research** – search provided domains or internal knowledge base
3. **Draft** – generate the first version of the deliverable
4. **Critique** – a second agent pass checks the draft against the rubric
5. **Revise** – rewrite failures and loop back to Critique
6. **Export** – write the final file to the client’s folder

I set a maximum of three revision loops so the agent cannot spin forever.

### Step 3: Add human-in-the-loop checkpoints

I never send agent output straight to a client. The pipeline pauses at the export step and sends me a notification. I review a sample—usually 10 percent of the items, or every item if the project is under 20 records. If I see a pattern of errors, I adjust the rubric and rerun the batch.

### Step 4: Price the project

I price by value, not by hours. For a competitor research project that takes me two hours of review but would take a junior freelancer two days, I charge a flat fee based on the market rate for the deliverable, not on my time. My API costs are usually under 5 percent of the project fee.

### Step 5: Deliver and document

I deliver the final files along with a one-page note explaining that parts of the work were assisted by automated drafting and reviewed by me. I keep the agent logs and my rubric in the project folder so I can reuse the setup for the next client with minimal changes.

## One honest limitation

Agents are brittle at the edges. They handle structured, repetitive work well
