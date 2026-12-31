# AI agent workflows

## Designing Timeless AI Agent Workflows

I design AI agent workflows for a self‑service earnings platform. My process is built around three pillars: trigger, execution, and verification.

**Trigger** – I use a webhook that fires whenever a user submits a request. The webhook payload includes a JSON object with a `task_id`, a `user_token`, and a `priority` flag. I store the payload in a PostgreSQL table called `agent_queue`. The table has indexes on `task_id` and `priority` to keep look‑ups fast.

**Execution** – I spin up a Docker container for each task. Inside the container I run a Python script that uses LangChain to chain together three modules: a data‑fetcher, a reasoning engine, and a response formatter. The data‑fetcher calls the OpenAI API with a `max_tokens` limit of 500 and a `temperature` of 0.2 to keep output deterministic. The reasoning engine runs a custom Python function that filters results based on a rule set stored in a SQLite database. The response formatter wraps the final answer in a JSON structure that matches the platform’s API contract.

I typically run four agents in parallel, each allocated 500 MB of RAM and a CPU quota of 0.5 cores. The Docker compose file defines a network called `agent_net` and mounts a shared volume `/data` for the SQLite database. I monitor the containers with cAdvisor, which reports an average CPU usage of 35 % and memory usage of 420 MB per agent.

**Verification** – After the response is generated, I push it to a Redis queue for asynchronous validation. A separate worker reads the job, checks the answer against a set of regex patterns, and records a pass/fail flag in the `agent_results` table. If the answer fails, I trigger a retry with a back‑off factor of 2, up to three attempts.

### Concrete Steps I Follow

1. **Create the webhook endpoint** using FastAPI. The endpoint validates the incoming signature with an HMAC‑SHA256 key and returns a 202 status code.  
2. **Insert the payload** into `agent_queue` inside a transaction that also sets the `status` column to `pending`.  
3. **Launch the Docker container** with `docker run -d --name agent_$TASK_ID --cpus=0.5 --memory=500m myagent:latest`.  
4. **Stream logs** to CloudWatch; I set a retention policy of 30 days to keep the log history manageable.  
5. **Collect the final JSON** from the container’s stdout, parse it, and insert the result into `agent_results`.  
6. **Send a notification** to the user via the platform’s SMS gateway, including the `task_id` and a status indicator.

### Tools and Numbers I Rely On

- **Python 3.11** with libraries: `langchain==0.2.12`, `openai==1.28.0`, `fastapi==0.110.0`.  
- **Docker 24.0** for container isolation.  
- **PostgreSQL 15** with a connection pool size of 20.  
- **Redis 7.2** for the validation queue, with a max key size of 512 KB.  
- **cAdvisor 0.45** for resource monitoring; I set alerts when CPU exceeds 70 % for more than 5 minutes.  
- **GitHub Actions** for CI/CD; each workflow runs a lint step, a unit‑test suite, and a Docker image build
