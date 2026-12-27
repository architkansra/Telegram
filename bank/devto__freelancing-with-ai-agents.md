# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I started using AI agents for freelance work after I lost a project because I quoted too many hours for repetitive research. The client wanted competitor summaries across ten industries. I built a small agent that scraped public pages, extracted pricing and positioning, and dumped it into a spreadsheet. I delivered in two hours what would have taken me two days. I charged the same project fee. That was the moment I stopped treating agents as experiments and started treating them as subcontractors I manage.

Here is the workflow I use now.

## 1. Sell the outcome, not the hours

Clients do not pay for how long you sit at the keyboard. They pay for a finished asset. When I scope a project, I write the deliverable first: a market brief, a set of SEO article outlines, a cleaned CRM export, or a prototype landing page. Then I decide which parts an agent can handle and which parts require my judgment.

I bill flat project fees between $800 and $2,400 depending on scope. If an agent cuts my delivery time from three days to four hours, my effective rate goes up. I do not disclose my internal stack in the contract unless the client asks. I disclose that I use automated tools to accelerate research and drafting, and that a human reviews everything before delivery.

## 2. Break the project into agent-ready chunks

Agents fail when you give them vague goals like "do my freelance writing." They succeed when the input, output, and success criteria are rigid.

I split a typical project into three layers:

- **Research agent:** Queries search APIs, reads pages, extracts structured facts, and saves them to a database.
- **Drafting agent:** Takes the extracted facts and writes a first draft according to a style guide I provide.
- **Review layer:** Me. I read the output, fix hallucinations, add client-specific nuance, and format the final file.

For example, if a client hires me to write eight industry blog posts, the research agent pulls the top five competitors for each keyword, summarizes their headings and word counts, and outputs a JSON file. The drafting agent uses that JSON plus my outline template to write drafts. I spend ninety minutes editing all eight drafts instead of writing them from scratch.

## 3. The stack I actually use

I keep the toolbox small so I am not rewriting pipelines every month.

- **LLM API:** Anthropic or OpenAI, depending on which model handles the specific task better. I pay per token, usually $2 to $8 per project in API costs.
- **Orchestration:** CrewAI or LangGraph. I define roles, give each agent a backstory and a goal, and chain them so the output of one becomes the input of the next.
- **Memory:** pgvector or Pinecone. I store client brand guidelines, past work, and style preferences so the agent can reference them without me re-pasting everything.
- **Glue:** Make or Zapier to move data between the client’s Google Sheet, my agent, and my delivery folder.
- **Tracking:** Airtable. I log every project, the agent cost, my time spent, and the final fee.

I avoid no-code agent platforms that lock me into their pricing. I prefer writing Python scripts I own and can move to another server.

## 4. Human-in-the-loop checkpoints

An agent is not an autopilot. It is a junior assistant who works fast but lies with confidence.

Before anything reaches a client, I run three checkpoints:

1. **Fact check:** I verify every statistic, URL, and company name the agent pulled. Agents hallucinate sources constantly.
2. **Voice check:** I read the draft aloud. If it sounds like generic marketing sludge, I rewrite the opening and closing paragraphs.
