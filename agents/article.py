import base64
import re
from datetime import datetime, timezone

import httpx

import config
from agents.base import BaseAgent
from approvals import Proposal



class ArticleAgent(BaseAgent):
    name = "article"

    def __init__(self, queue, notifier, interval_seconds: int, topics: list[str]) -> None:
        super().__init__(queue, notifier, interval_seconds)
        self.topics = topics
        self._index = 0

    async def propose(self) -> list[Proposal]:
        import time as time_mod

        from radar import trending_topics

        fresh = await trending_topics()
        slot = int(time_mod.time() // max(self.interval_seconds, 1))
        if fresh:
            topic = fresh[slot % len(fresh)]
        else:
            topic = self.topics[slot % len(self.topics)]
        self._index = slot + 1
        content, approved = await self._write(topic)
        if not content:
            return []
        from works import record_fingerprint

        if not record_fingerprint(self.name, content):
            import errorbox

            errorbox.record_error(
                "dupe_content",
                f"{self.name}: same article content dobara bana - is cycle skip",
                heal="agle cycle naya topic slot aayega",
            )
            return []
        from works import with_promo

        content = with_promo("article", content)
        slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
        return [
            Proposal(
                id="pending",
                job=self.name,
                title=f"Publish article: {topic}",
                body=content,
                payload={"slug": slug, "content": content},
                requires_approval=False,
            )
        ]

    async def execute(self, proposal: Proposal) -> str:
        token = config.GITHUB_TOKEN
        if not token:
            return "key missing: GITHUB_TOKEN not set - article approved par publish nahi hua."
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
        try:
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
        except Exception as exc:
            import errorbox

            errorbox.record_error(
                self.name,
                f"article publish fail: {type(exc).__name__}: {str(exc)[:120]}",
                heal="agle cycle me fresh topic auto-try hoga",
            )
            return f"Article publish FAIL (API error): {type(exc).__name__} - agli run me retry"
        return f"Published to {config.GITHUB_REPO}:{path}"

    async def _write(self, topic: str) -> str:
        import errorbox

        try:
            return await self._write_inner(topic)
        except Exception as exc:
            errorbox.record_error(
                self.name,
                f"article _write fail: {type(exc).__name__}: {str(exc)[:120]}",
                heal="agle cycle me fresh topic auto-try hoga",
            )
            return "", False

    async def _write_inner(self, topic: str) -> str:
        from llm import brain
        from radar import research_brief

        brief = await research_brief()
        context = f"\n\nCurrent research from our trend radar:\n{brief}" if brief else ""
        ai_article = await brain(
            f"Write an original article about: {topic}"
            f"{context}\n"
            "Use the research to make the article current, specific and better "
            "than competing articles on the same topic.",
            system=(
                "You are a professional blog writer. Write a complete, "
                "original, engaging article in markdown with headings. "
                "Natural human tone — conversational rhythm, varied sentences, "
                "no robotic AI phrasing, no clichés. Readers should feel a "
                "human expert wrote it."
            ),
            big=True,
        )
        if ai_article:
            from llm import polish_until_approved

            ai_article, approved = await polish_until_approved(
                ai_article, "Blog Article", topic, big=True
            )
            return ai_article, approved
        return "", False

