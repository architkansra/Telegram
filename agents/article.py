import base64
import re
from datetime import datetime, timezone

import httpx

import config
from agents.base import BaseAgent
from approvals import Proposal

MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"


class ArticleAgent(BaseAgent):
    name = "article"

    def __init__(self, queue, notifier, interval_seconds: int, topics: list[str]) -> None:
        super().__init__(queue, notifier, interval_seconds)
        self.topics = topics
        self._index = 0

    async def propose(self) -> list[Proposal]:
        topic = self.topics[self._index % len(self.topics)]
        self._index += 1
        content = await self._write(topic)
        slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
        return [
            Proposal(
                id="pending",
                job=self.name,
                title=f"Publish article: {topic}",
                body=content,
                payload={"slug": slug, "content": content},
            )
        ]

    async def execute(self, proposal: Proposal) -> str:
        token = config.GITHUB_TOKEN
        if not token:
            return "GITHUB_TOKEN not set; article was approved but not published."
        date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        path = f"articles/{date}-{proposal.payload['slug']}.md"
        content = base64.b64encode(proposal.payload["content"].encode()).decode()
        url = f"https://api.github.com/repos/{config.GITHUB_REPO}/contents/{path}"
        headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
        body = {
            "message": f"article: {proposal.title}",
            "content": content,
            "branch": config.GITHUB_BRANCH,
        }
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.put(url, headers=headers, json=body)
            if response.status_code == 422:
                sha_response = await client.get(
                    f"{url}?ref={config.GITHUB_BRANCH}", headers=headers
                )
                if sha_response.status_code == 200:
                    body["sha"] = sha_response.json()["sha"]
                    response = await client.put(url, headers=headers, json=body)
            response.raise_for_status()
        return f"Published to {config.GITHUB_REPO}:{path}"

    async def _write(self, topic: str) -> str:
        if not config.MISTRAL_API_KEY:
            return self._template_article(topic)
        payload = {
            "model": "mistral-small-latest",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a professional blog writer. Write a complete, "
                        "original, engaging article in markdown with headings."
                    ),
                },
                {"role": "user", "content": f"Write an original article about: {topic}"},
            ],
        }
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                MISTRAL_URL,
                headers={"Authorization": f"Bearer {config.MISTRAL_API_KEY}"},
                json=payload,
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]

    def _template_article(self, topic: str) -> str:
        return (
            f"# {topic}\n\n"
            f"{topic} is one of the fastest growing opportunities online today.\n\n"
            "## Why it matters\n\n"
            "More people are looking for flexible ways to earn online, and this "
            "space keeps growing every year.\n\n"
            "## Getting started\n\n"
            "1. Pick a niche you genuinely care about.\n"
            "2. Publish consistently and track what works.\n"
            "3. Reinvest early wins into better tools and reach.\n\n"
            "## Conclusion\n\n"
            "Start small, stay consistent, and results will compound over time.\n"
        )
