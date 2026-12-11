import random

import httpx

import config
from agents.base import BaseAgent
from approvals import Proposal


class SocialPostAgent(BaseAgent):
    name = "social"

    def __init__(self, queue, notifier, interval_seconds: int) -> None:
        super().__init__(queue, notifier, interval_seconds)

    def _ready(self) -> bool:
        return bool(
            config.POSTING_WEBHOOK_URL
            or (config.BLUESKY_HANDLE and config.BLUESKY_APP_PASSWORD)
        )

    async def _qa_review(self, text: str, topic: str) -> str:
        import errorbox

        try:
            return await self._qa_review_inner(text, topic)
        except Exception as exc:
            errorbox.record_error(
                self.name,
                f"qa_review fail: {type(exc).__name__}: {str(exc)[:120]} - post skip",
                heal="agle cycle me fresh topic auto-try hoga",
            )
            return ""

    async def _qa_review_inner(self, text: str, topic: str) -> str:
        import errorbox

        from llm import brain, manager_review
        from radar import research_brief

        brief = await research_brief()
        for round_no in range(1, 4):
            ok, issues, healthy = await manager_review(text, "Social Post", brief)
            if not healthy:
                return text
            if ok:
                return text
            errorbox.record_event("reject", self.name, f"QA reject (round {round_no}/3): {issues[:80]}")
            remake = await brain(
                f"Topic: {topic}\n"
                f"The QA manager rejected this social post with these issues: {issues}\n"
                f"Rewrite the complete post fixing every issue.\n\nOriginal post:\n{text}",
                system=(
                    "You write punchy, human-sounding viral-style posts. "
                    "Rules: max 220 characters, 2-3 relevant hashtags, plain "
                    "text only, no quotes around the text, no markdown."
                ),
                big=False,
            )
            if not remake:
                return text
            text = remake.strip().strip('"')
        errorbox.record_error(
            "social",
            f"3 QA rounds ke baad bhi reject - post skip (junk public nahi jayega), topic: {topic[:60]}",
            heal="agle cycle me fresh topic + fresh draft auto-try hoga",
        )
        return ""

    async def propose(self) -> list[Proposal]:
        import errorbox

        from llm import brain
        from radar import trending_topics

        if not self._ready():
            errorbox.record_error(
                "setup",
                "social: POSTING_WEBHOOK_URL bhi nahi, BLUESKY keys bhi nahi - koi target nahi (skip)",
                heal="BLUESKY_HANDLE + BLUESKY_APP_PASSWORD secrets me add karo (webhook optional hai)",
            )
            return []
        fresh = await trending_topics()
        topic = random.choice(fresh) if fresh else random.choice(self.topics())
        text = await brain(
            f"Write one short social media post (max 220 characters) about: {topic}. "
            "Make it feel current — as if you know today's trends. "
            "Sound like a real human, not a bot — no robotic phrasing, no clichés. "
            "Include 2-3 relevant hashtags. No quotes around the text.",
            system="You write punchy, human-sounding viral-style posts.",
            big=False,
        )
        if not text:
            return []
        text = text.strip().strip('"')
        text = await self._qa_review(text, topic)
        if not text:
            return []
        from llm import final_post_gate, brain as _brain
        from radar import research_brief

        brief = await research_brief()
        ok, issues, healthy = await final_post_gate(text, "Social Post", brief)
        if not healthy:
            errorbox.record_error(
                self.name,
                "final gate par saare brains down (last-brain sweep bhi fail) - post BLOCK",
                heal="agli cycle dobara try karega",
            )
            return []
        if healthy and not ok:
            import errorbox

            errorbox.record_event("post_gate_remake", self.name, f"final gate reject: {issues[:100]} - remake")
            remake = await _brain(
                f"Topic: {topic}\nThe final gate rejected this social post: {issues}\n"
                f"Rewrite it: max 220 characters, human tone, 2-3 hashtags, plain text.\n\nOriginal:\n{text}",
                system="You write punchy, human-sounding viral-style posts.",
                big=False,
            )
            if remake:
                text = remake.strip().strip('"')
            ok2, issues2, healthy2 = await final_post_gate(text, "Social Post", brief)
            if healthy2 and not ok2:
                import errorbox

                errorbox.record_error(
                    self.name,
                    f"social post gate dono baar reject: {issues2[:120]}",
                    heal="agli cycle fresh topic auto-try karegi",
                )
                return []
            if not healthy2:
                import errorbox

                errorbox.record_error(
                    self.name,
                    "social post remake par brains down - bina voting post nahi hoga",
                    heal="agli cycle dobara try karega",
                )
                return []
        elif healthy:
            import errorbox

            errorbox.record_event("post_gate_pass", self.name, "final gate approve")
        from works import record_fingerprint

        if not record_fingerprint(self.name, text):
            import errorbox

            errorbox.record_error(
                "dupe_content",
                f"{self.name}: same social post dobara bana - is cycle skip",
                heal="agli cycle naya topic auto-aayega",
            )
            return []
        return [
            Proposal(
                id="pending",
                job=self.name,
                title=f"Post to social: {text[:50]}",
                body=text,
                payload={"text": text, "content": text},
                requires_approval=False,
            )
        ]

    def topics(self) -> list[str]:
        return [
            "AI tools for passive income",
            "Freelancing tips for beginners",
            "How to make money with a newsletter",
        ]

    async def execute(self, proposal: Proposal) -> str:
        if config.POSTING_WEBHOOK_URL:
            try:
                async with httpx.AsyncClient(timeout=60) as client:
                    response = await client.post(
                        config.POSTING_WEBHOOK_URL,
                        json={"text": proposal.payload["text"]},
                    )
                    response.raise_for_status()
            except Exception as exc:
                import errorbox

                errorbox.record_error(
                    self.name,
                    f"webhook post fail: {type(exc).__name__}: {str(exc)[:120]}",
                    heal="agle cycle me dobara try hoga",
                )
                return f"Webhook post FAIL: {type(exc).__name__} - agli run me retry"
            return "Posted via webhook."
        import executors

        return await executors.exec_bluesky(proposal)
