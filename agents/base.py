import asyncio
import logging
import re
import uuid

from approvals import ApprovalQueue, Proposal

_HARD_FAILURE_MARKERS = (
    "execution failed",
    "key missing",
    "no executor",
    "nahi mila",
    "nahi hua",
    "chat not found",
    "draft safe",
    "available nahi tha",
    "invalid_grant",
)
_SOFT_FAILURE_MARKERS = ("fail", "error", "not found")
_DRAFT_MARKERS = ("review karo", "queue ho gaya")
_SUCCESS_MARKERS = ("live:", "post live", "posted", "published", "done:")


def result_status(result: str) -> str:
    text = (result or "").lower()
    if any(m in text for m in _DRAFT_MARKERS):
        return "draft"
    if any(m in text for m in _HARD_FAILURE_MARKERS):
        return "failed"
    if any(m in text for m in _SUCCESS_MARKERS) and re.search(r"https?://", text):
        return "posted"
    if any(m in text for m in _SOFT_FAILURE_MARKERS):
        return "failed"
    return "posted"


class BaseAgent:
    name = "base"

    def __init__(self, queue: ApprovalQueue, notifier, interval_seconds: int) -> None:
        self.queue = queue
        self.notifier = notifier
        self.interval_seconds = interval_seconds

    async def start(self) -> None:
        logging.info("agent %s started (interval %ss)", self.name, self.interval_seconds)
        while True:
            try:
                await self.tick()
            except Exception as exc:
                import errorbox

                errorbox.record_error(self.name, f"tick crashed: {type(exc).__name__}: {exc}")
                logging.exception("agent %s tick failed", self.name)
            repost_now = False
            try:
                import state_store

                repost_now = state_store.consume_repost(self.name)
            except Exception:
                repost_now = False
            if repost_now:
                import errorbox

                errorbox.record_event("repost_now", self.name, "repost queue se turant dobara chala")
                continue
            await asyncio.sleep(self.interval_seconds)

    async def tick(self) -> None:
        import errorbox

        for proposal in await self.propose():
            try:
                await self._process_proposal(proposal)
            except Exception as exc:
                import logging

                logging.exception("proposal %s process fail", proposal.job)
                errorbox.record_error(
                    proposal.job,
                    f"proposal process fail: {type(exc).__name__}: {str(exc)[:150]}",
                    heal="baaki proposals chalte rahenge - agli run me ye dobara banega",
                )

    async def _process_proposal(self, proposal) -> None:
        import errorbox

        proposal.id = f"{self.name}-{uuid.uuid4().hex[:8]}"
        errorbox.record_event("drafted", proposal.job, proposal.title[:120])
        if proposal.requires_approval:
            await self.queue.submit(proposal)
            await self.notifier(proposal)
            return
        result = await self.queue.auto_execute(proposal)
        status = result_status(result)
        attempts = 1
        quota_markers = (
            "credits depleted",
            "payment required",
            "rate limit",
            "too many requests",
            "quota",
        )
        while (
            status == "failed"
            and attempts < 3
            and not any(m in (result or "").lower() for m in quota_markers)
        ):
            import errorbox

            errorbox.record_event(
                "post_retry", proposal.job, f"attempt {attempts}/3: {(result or '')[:100]}"
            )
            await asyncio.sleep(5 * attempts)
            result = await self.queue.auto_execute(proposal)
            status = result_status(result)
            attempts += 1
        logging.info("work %s result=%s: %s", proposal.job, status, (result or "")[:300])
        import state_store

        if status == "posted":
            try:
                import works as works_mod

                works_mod.record_fingerprint(
                    proposal.job, proposal.payload.get("content") or proposal.body
                )
            except Exception:
                pass
        raw_links = re.findall(r"https?://\S+", result or "")
        clean_links = [re.sub(r"[)'\";.,]+$", "", lnk) for lnk in raw_links]
        first_link = next(iter(dict.fromkeys(clean_links)), "") if status == "posted" else ""
        state_store.record_result(proposal.job, status, first_link)
        body = f"{proposal.summary()}\n\nResult: {result}"
        links = raw_links
        if links:
            body += "\n\n\U0001f517 PUBLISHED LINKS\n" + "\n".join(dict.fromkeys(links))
        if status == "posted" and links:
            import errorbox

            try:
                await errorbox.check_links(list(dict.fromkeys(links)))
                await errorbox.verify_link_content(list(dict.fromkeys(links)), proposal.body)
                errorbox.verify_platform_links(proposal.job, links)
            except Exception as exc:
                errorbox.record_error(
                    proposal.job,
                    f"link verification fail: {type(exc).__name__}: {str(exc)[:120]}",
                    heal="post live hai - sirf link-check skip hua, summary aage jayegi",
                )
        if status == "failed":
            import errorbox

            fixes = errorbox.diagnose(result)
            if fixes:
                body += "\n\n\U0001fa7a AUTO-DIAGNOSIS\n" + "\n".join(f"- {fix}" for fix in fixes)
            errorbox.record_error(proposal.job, result, "")
        prefix = {
            "posted": "\u2705 Manager approved + auto-posted: ",
            "draft": "\U0001f4dd Draft ready (review karo): ",
            "failed": "\u26a0\ufe0f Post FAIL (agle run me retry): ",
        }.get(status, f"\u274c {status}: ")
        report = Proposal(
            id=f"{proposal.id}-auto",
            job=proposal.job,
            title=f"{prefix}{proposal.title}",
            body=body,
            requires_approval=False,
            payload={"post_status": status},
        )
        await self.notifier(report)

    async def propose(self) -> list[Proposal]:
        raise NotImplementedError
