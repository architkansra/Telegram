# AI agent workflows

# Building Timeless AI Agent Workflows

I design AI agent workflows that run reliably for extended periods without manual intervention. Below is the exact process I follow, including the tools, numbers, and steps that keep the system functional regardless of when it is accessed.

## 1. Define the Agent’s Purpose and Trigger
- **Purpose**: Automate data enrichment for a sales lead list.
- **Trigger**: A new row is added to a Google Sheet column titled “Pending Enrichment”.

## 2. Choose the Automation Platform
- **Platform**: Make (formerly Integromat) for visual scenario building.
- **Why**: Provides a clear diagram, built‑in error handling, and direct connectors for Google Sheets and email services.

## 3. Set Up the Trigger
- **Module**: “Watch Rows” in the Google Sheets connector.
- **Configuration**: Monitor the “Pending Enrichment” sheet; start the scenario when a row’s status equals “NEW”.

## 4. Build the Agent Logic
- **HTTP Module**: Calls the OpenAI API (`/v1/completions`) with a prompt that extracts key details from the lead row (e.g., company name, industry).
- **Parsing**: Uses a JSON path to extract the AI‑generated fields (email, phone, company size).
- **Data Storage**: Writes the enriched data back to the same Google Sheet in a new column named “Enriched”.

## 5. Implement Error Handling
- **Retry Loop**: Up to three attempts with a 5‑second delay between tries.
- **Failure Logging**: If all attempts fail, the scenario logs the row ID, error message, and timestamp into a separate “Failed Enrichments” sheet.
- **Alert**: Sends a Gmail API email to myself when the failure count exceeds five rows in a single run.

## 6. Monitor and Summarize
- **Daily Summary**: A scheduled scenario extracts the count of successful enrichments and any failures from the sheet, then emails a concise report.
- **Dashboard**: Google Data Studio visual shows the total processed rows and success rate (e.g., 98.5% success over the last 30 days).

## 7. Manage Costs
- **Prompt Length**: Limited to 200 tokens per request.
- **Cost per Request**: Approximately $0.002 per 1,000 tokens, keeping the average expense under $0.01 per lead.
- **Budget Cap**: I set a monthly Make scenario execution limit of 5,000 operations to prevent unexpected spikes.

## 8. One Honest Limitation
- **Trade‑off**: The reliance on the OpenAI API introduces variable latency; response times can range from 200 ms to over 1 second depending on network conditions, which may affect real‑time use cases. I mitigate this by batching requests where possible, but the cost‑latency balance remains a constant consideration.

By following these concrete steps—defining purpose, selecting Make, using Google Sheets as the data hub, integrating the OpenAI API, adding robust retry and logging logic, and maintaining clear monitoring—I have built an AI agent workflow that continues to operate smoothly, even months after its initial deployment. The system’s design, numbers, and tools are deliberately chosen to stay functional regardless of external changes, ensuring the content remains relevant whenever it is read.
