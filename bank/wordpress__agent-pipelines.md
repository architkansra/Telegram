# Agent pipelines

# Agent Pipelines

I design agent pipelines that move data from ingestion to final output with minimal manual intervention. Below is the workflow I follow, the tools I rely on, and the trade‑offs I manage on a daily basis.

## 1. Define the data contract  

I start by writing a Pydantic model that describes every field an agent receives and produces. This gives me automatic validation and clear type hints. For example:

```python
class AgentInput(BaseModel):
    task_id: str
    payload: dict

class AgentOutput(BaseModel):
    result_id: str
    processed: dict
```

The model is versioned in a Git repository, so any change is tracked without needing a timeline note.

## 2. Containerize each agent  

I package each agent in its own Docker image. The image contains:

- Python 3.11 runtime  
- Required libraries (e.g., `numpy`, `pandas`, `torch`) installed via a `requirements.txt` file  
- A lightweight entrypoint script that reads from standard input, runs the core logic, and writes JSON to standard output  

I tag images with a semantic identifier (e.g., `agent-v1.2`) and push them to a private registry. The container runs with a resource limit of 2 CPU cores and 4 GB RAM, which keeps the host responsive when many agents run concurrently.

## 3. Queue the work  

I use RabbitMQ as the message broker. Each task is published to a queue named `agent_tasks`. The queue configuration includes:

- Durable queues so messages survive broker restarts  
- Acknowledgment mode to ensure at‑least‑once delivery  
- A maximum of 10 000 unacknowledged messages per queue, preventing memory blow‑up  

The producer code looks like:

```python
connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
channel = connection.channel()
channel.queue_declare(queue='agent_tasks', durable=True)
channel.basic_publish(
    exchange='',
    routing_key='agent_tasks',
    body=json.dumps(input_data),
    properties=pika.BasicProperties(
        delivery_mode=2,  # make message persistent
    )
)
channel.close()
```

## 4. Worker deployment  

I launch a pool of worker containers, each running a consumer loop:

```python
def consume():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='agent_tasks', durable=True)
    channel.basic_qos(prefetch_count=50)  # limit in‑flight tasks
    channel.basic_consume(
        queue='agent_tasks',
        on_message_callback=handle_message,
        auto_ack=False
    )
    channel.start_consuming()
```

The `handle_message` function:

1. Parses the JSON payload into the `AgentInput` model.  
2. Executes the agent logic inside the Docker container via a subprocess call.  
3. Validates the output with `AgentOutput`.  
4. Publishes the result to a separate queue `agent_results`.  

Each worker processes up to 50 messages at a time, which balances latency and resource usage.

## 5. Persist intermediate state  

I store the state of each task in a MySQL table with the following columns:

- `task_id` (primary key)  
- `status` (enum: pending, running, completed, failed)  
- `payload` (JSON)  
- `result` (JSON, nullable)  

When a worker starts processing a task, it updates the status to `running`. Upon completion, it writes the result and sets the status to `completed`. This approach gives me a reliable audit trail without needing
