import random

import httpx

import config
from agents.base import BaseAgent
from approvals import Proposal


class SocialPostAgent(BaseAgent):
    name = "social"

    def __init__(self, queue, notifier, interval_seconds: int, templates: list[str]) -> None:
        super().__init__(queue, notifier, interval_seconds)
        self.templates = templates

    async def propose(self) -> list[Proposal]:
        from llm import brain
        from radar import trending_topics

        fresh = await trending_topics()
        topic = random.choice(fresh) if fresh else random.choice(self.topics())
        text = await brain(
            f"Write one short social media post (max 220 characters) about: {topic}. "
            "Make it feel current — as if you know today's trends. "
            "Include 2-3 relevant hashtags. No quotes around the text.",
            system="You write punchy, human-sounding viral-style posts.",
            big=False,
        )
        if not text:
            text = random.choice(self.templates).format(topic=topic)
        text = text.strip().strip('"')
        return [
            Proposal(
                id="pending",
                job=self.name,
                title=f"Post to social: {text[:50]}",
                body=text,
                payload={"text": text},
            )
        ]

    def topics(self) -> list[str]:
        return [
            "AI tools for passive income",
            "Freelancing tips for beginners",
            "How to make money with a newsletter",
        ]

    async def execute(self, proposal: Proposal) -> str:
        if not config.POSTING_WEBHOOK_URL:
            return "POSTING_WEBHOOK_URL not set; post was approved but only simulated."
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                config.POSTING_WEBHOOK_URL,
                json={"text": proposal.payload["text"]},
            )
            response.raise_for_status()
        return "Posted via webhook."
