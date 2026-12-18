import asyncio
import hashlib
import os
import random
import re
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone

import config

from agents.base import BaseAgent
from approvals import Proposal


@dataclass
class Work:
    name: str
    label: str
    interval_seconds: int
    kind: str
    requires: list = field(default_factory=list)
    topics: list = field(default_factory=list)
    owner_approval: bool = False


PROMO_FOOTER = (
    "\n\n---\n\n"
    "🤖 *Ye content AI agents ne khud banaya aur publish kiya.* "
    "Roz automation + earning tips ke liye follow karo: "
    "[@saanchitagents](https://t.me/saanchitagents) "
    "| 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)"
)
PUBLIC_KINDS = {"article", "post", "digest", "deal", "design", "product", "ebook"}


def with_promo(kind: str, content: str) -> str:
    if kind not in PUBLIC_KINDS or not content or "t.me/saanchitagents" in content:
        return content
    return content.rstrip() + PROMO_FOOTER


CATALOG = [
    Work("devto", "dev.to article", 14400, "article", ["DEVTO_API_KEY"],
         ["AI tools for passive income", "Freelancing with AI agents", "Automation side hustles"]),
    Work("hashnode", "Hashnode article", 17280, "article", ["HASHNODE_API_KEY"],
         ["AI agent workflows", "Zero-cost automation", "Developer productivity with AI"]),
    Work("pinterest", "Pinterest design pin", 17280, "design", ["PINTEREST_TOKEN"],
         ["Automation merch quote", "AI agents tee design", "Earning motivation design"],
         owner_approval=True),
    Work("telegraph", "Telegraph article", 21600, "article", [],
         ["Passive income systems", "AI workflows", "Online earning basics"]),
    Work("wordpress", "WordPress post", 17280, "article",
         ["WORDPRESS_SITE_URL", "WORDPRESS_ACCESS_TOKEN"],
         ["Content automation", "Agent pipelines", "Creator economy"]),
    Work("bluesky", "Bluesky post", 14400, "post", ["BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"],
         ["AI agents", "Automation tips", "Earning online"]),
    Work("medium", "Medium article", 17280, "article", ["MEDIUM_TOKEN"],
         ["AI earning systems", "Zero-cost automation playbooks", "Creator economy tools"]),
    Work("mastodon", "Mastodon post", 14400, "post", ["MASTODON_TOKEN"],
         ["AI agents", "Automation tips", "Earning online"]),
    Work("nostr", "Nostr post", 14400, "post", [],
         ["AI agents", "Automation tips", "Earning online"]),
    Work("buttondown", "Newsletter issue", 86400, "digest", ["BUTTONDOWN_API_KEY"],
         ["Weekly AI earning digest", "Automation roundup", "Creator tools update"]),
    Work("telegram_channel", "Telegram channel post", 17280, "post", ["TELEGRAM_CHANNEL_ID"],
         ["AI earning tips", "Automation guides", "Tool recommendations"]),
    Work("stars_paid_media", "Stars paid content", 21600, "premium", ["TELEGRAM_CHANNEL_ID"],
         ["Premium automation guide", "Members-only playbook"]),
    Work("star_subscriptions", "Subscriber-only post", 86400, "premium", ["TELEGRAM_CHANNEL_ID"],
         ["Monthly deep dive", "Members roadmap"]),
    Work("suggested_posts", "Suggested posts checklist", 86400, "checklist", [],
         ["Enable Suggested Posts on channel"]),
    Work("ads_revenue", "Ads revenue checkpoint", 86400, "checklist", [],
         ["Channel 1000+ subscribers status"]),
    Work("affiliate_deals", "Affiliate deal post", 17280, "deal", ["AMAZON_PARTNER_TAG"],
         ["Best AI tools deals", "Automation gear picks", "Book deals for creators"]),
    Work("teepublic", "TeePublic design", 86400, "design", [],
         ["Motivational quote tees", "AI humor merch", "Minimalist slogan designs"]),
    Work("itchio", "itch.io product", 86400, "product", ["ITCHIO_API_KEY"],
         ["Notion-style templates", "Prompt packs", "Indie toolkits"]),
    Work("apify", "Apify actor spec", 86400, "spec", ["APIFY_TOKEN"],
         ["Price tracker actor", "Deal scraper actor", "Review collector actor"]),
    Work("rapidapi", "RapidAPI listing", 86400, "spec", [],
         ["Text tools API", "Content summarizer API"]),
    Work("github_sponsors", "Sponsors project update", 86400, "checklist", [],
         ["Open-source tool release"]),
    Work("mini_app", "Mini App milestone", 86400, "checklist", [],
         ["Storefront mini app build"]),
]

BIG_BRAIN_JOBS = {"article", "itchio"}

CAMPAIGN_WINDOW_S = 21600
_CAMPAIGN_KINDS = {"article", "post", "digest", "design", "premium"}


def work_blocked(work) -> str:
    import json as _json

    missing = [k for k in (work.requires or []) if not getattr(config, k, "")]
    if missing:
        return f"secrets missing: {', '.join(missing)}"
    try:
        path = os.path.join(config.STATE_DIR, "pending_manual.json")
        with open(path, encoding="utf-8") as handle:
            data = _json.load(handle)
        items = data.get("items", []) if isinstance(data, dict) else []
        expired = [
            k
            for k in (work.requires or [])
            if any(
                str(it.get("id", "")) == f"expiry:{k}" and it.get("status", "open") == "open"
                for it in items
                if isinstance(it, dict)
            )
        ]
        if expired:
            return f"token EXPIRED: {', '.join(expired)} - re-auth ka intezaar, quota bachaya"
    except Exception:
        pass
    return ""


def _slug_of(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:60]


TOPIC_BLOCK_SECONDS = 24 * 3600


def _blocked_slugs(state: dict) -> set:
    import time as time_mod

    now = time_mod.time()
    blocks = state.get("topic_blocklist") or {}
    return {s for s, t in blocks.items() if now - float(t or 0) < TOPIC_BLOCK_SECONDS}


def _block_topic(state_store, topic: str, why: str) -> None:
    import time as time_mod

    import errorbox

    state = state_store.load()
    now = time_mod.time()
    blocks = {
        s: t
        for s, t in (state.get("topic_blocklist") or {}).items()
        if now - float(t or 0) < TOPIC_BLOCK_SECONDS
    }
    slug = _slug_of(topic)
    if slug:
        blocks[slug] = now
    state["topic_blocklist"] = blocks
    camp = state.get("campaign") or {}
    if _slug_of(str(camp.get("topic") or "")) == slug and float(camp.get("until") or 0) > now:
        camp["until"] = 0
        state["campaign"] = camp
        errorbox.record_event(
            "campaign_kill",
            "system",
            f"rejected topic campaign se bahar: {topic[:50]}",
        )
    state_store.save(state)
    errorbox.record_event("topic_block", "system", f"24h deny-list ({why}): {topic[:50]}")


def _content_fp(text: str) -> str:
    norm = re.sub(r"\s+", " ", (text or "").lower()).strip()
    return hashlib.sha1(norm.encode("utf-8")).hexdigest()[:16]


async def _brain_topics(work: Work, taken: set) -> list:
    import json as json_mod

    import llm

    examples = sorted(taken)[:12] if taken else []
    prompt = (
        f"Work: {work.label}. Give 5 brand-new, specific, never-published topic "
        "ideas for this work's niche (AI earning, automation, digital products). "
        f"Never repeat or paraphrase these existing topics: {examples}. "
        "Respond with ONLY a JSON list of 5 strings."
    )
    text = await llm.brain(prompt, big=False)
    try:
        start, end = text.find("["), text.rfind("]")
        items = json_mod.loads(text[start : end + 1])
        return [str(i)[:80] for i in items if str(i).strip()][:5]
    except Exception:
        return []


MAX_DRAFT_TRIES = 3
READY_QUEUE_MAX = 5
BRIDGE_MAX = int(os.getenv("BRIDGE_MAX", "5"))


async def _draft_till_pass(work: Work, topic: str, tries: int = MAX_DRAFT_TRIES) -> str:
    import errorbox

    try:
        content = await make_ai_draft(work, topic)
    except Exception as exc:
        errorbox.record_error(work.name, f"draft_till_pass fail: {type(exc).__name__}: {str(exc)[:120]}")
        return ""
    for attempt in range(2, tries + 1):
        if content:
            break
        errorbox.record_event("draft_retry", work.name, f"attempt {attempt}/{tries}: {topic[:50]}")
        await asyncio.sleep(10 * (attempt - 1))
        try:
            content = await make_ai_draft(work, topic)
        except Exception as exc:
            errorbox.record_error(work.name, f"draft retry fail: {type(exc).__name__}: {str(exc)[:120]}")
            content = ""
    return content


async def make_ai_draft(work: Work, topic: str) -> str:
    from llm import brain
    from radar import research_brief

    big = work.name in BIG_BRAIN_JOBS
    brief = await research_brief()
    system = (
        f"You generate ready-to-publish content for the '{work.label}' work "
        "of an automated online-earning system. Content must be complete, "
        "specific and immediately usable. Write like a human practitioner "
        "sharing real experience: first-person voice, concrete details, "
        "specific numbers/tools/steps you can stand behind, and one honest "
        "limitation or trade-off. Never open with generic AI phrasing "
        "(like 'In today's fast-paced world' or 'In the realm of'). No "
        "robotic tone, no clichés, no emoji spam. Readers should feel a "
        "human expert wrote it. For articles/lists, prefer roundup or "
        "list-post format (specific tools with real prices) - list posts "
        "are the #1 organic/affiliate driver. Structure headings and give "
        "direct quotable answers so AI answer engines can cite them (AEO). "
        "When recommending deal/affiliate tools, prefer programs with "
        "recurring commissions over one-time payouts. Lead with the "
        "outcome, not the technology - 'save 20 hours a week' beats "
        "'uses AI'. Use specific outcome-based names and concrete "
        "numbers over generic or poetic phrasing."
    )
    context = f"\n\nCurrent research from our trend radar:\n{brief}" if brief else ""
    prompt = (
        f"Topic: {topic}\n"
        "Write complete ready-to-publish content in markdown. "
        "Start with a title heading."
        f"{context}\n"
        "Use the research to make the content current, specific and better "
        "than competing content on the same topic."
    )
    try:
        content = await brain(prompt, system=system, big=big)
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            work.name,
            f"draft brain fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="agle attempt/run me dobara",
        )
        return ""
    from llm import humanize

    return await humanize(content, big=big)


def effective_interval(work: Work) -> int:
    try:
        import settings as settings_mod

        override = settings_mod.Settings().get(work.name, "interval_seconds")
        if isinstance(override, int) and override >= 60:
            return override
    except Exception:
        pass
    return work.interval_seconds


class GenericWorkAgent(BaseAgent):
    def __init__(self, queue, notifier, work: Work) -> None:
        super().__init__(queue, notifier, effective_interval(work))
        self.name = work.name
        self.work = work
        self._index = 0

    def _campaign_topic(self, state_store, candidates: list, seen: list) -> str:
        import time as time_mod

        if self.work.kind not in _CAMPAIGN_KINDS or not candidates:
            return ""
        state = state_store.load()
        camp = state.get("campaign") or {}
        topic = str(camp.get("topic") or "")
        now = time_mod.time()
        import errorbox

        if not topic or now > float(camp.get("until") or 0):
            prev_slug = _slug_of(camp.get("topic") or "")
            blocked = _blocked_slugs(state)
            topic = next(
                (
                    c
                    for c in candidates
                    if _slug_of(c) not in seen
                    and _slug_of(c) != prev_slug
                    and _slug_of(c) not in blocked
                ),
                "",
            )
            if not topic:
                return ""
            state["campaign"] = {
                "topic": topic,
                "until": now + CAMPAIGN_WINDOW_S,
                "started_by": self.work.name,
                "used_by": [self.work.name],
            }
            state_store.save(state)
            errorbox.record_event(
                "campaign_start",
                self.work.name,
                f"topic: {topic[:50]} - 6h window, sab content works isko use karenge",
            )
            return topic
        if self.work.name in (camp.get("used_by") or []):
            return ""
        if _slug_of(topic) in seen or _slug_of(topic) in _blocked_slugs(state):
            return ""
        camp.setdefault("used_by", []).append(self.work.name)
        state["campaign"] = camp
        state_store.save(state)
        errorbox.record_event(
            "campaign_join", self.work.name, f"campaign topic: {topic[:50]}"
        )
        return topic

    async def propose(self) -> list[Proposal]:
        import errorbox
        import state_store

        if state_store.load().get("posting_pause"):
            return []
        blocked_reason = work_blocked(self.work)
        if blocked_reason:
            errorbox.record_event("requirement_skip", self.work.name, blocked_reason)
            if blocked_reason.startswith("secrets missing"):
                try:
                    import reminder

                    reminder.add_item(
                        f"{self.work.name}: setup/secret fail - {blocked_reason}",
                        category="setup",
                    )
                except Exception:
                    pass
            return []
        if self.work.name == "teepublic" or self.work.kind not in PUBLIC_KINDS:
            try:
                return await self._produce()
            except Exception as exc:
                errorbox.record_event("produce_crash", self.work.name, f"{type(exc).__name__} - is cycle me skip, agli cycle fresh")
                return []
        # R240 NEVER-STOP (user full-authority): queue FIRST, bank fallback HAR DIN
        # (pehle: bank sirf even UTC days pe aur bank-first - queue khali hone pe bhi posting ruk jati thi)
        state = state_store.load()
        queue = self._queue(state)
        while queue:
            slot = queue[0]
            if self._slot_stale(state, slot):
                errorbox.record_event(
                    "ready_slot_stale",
                    self.work.name,
                    f"slot content purana ho chuka - discard, fresh generate: {str(slot.get('topic'))[:50]}",
                )
                self._queue_drop()
                state = state_store.load()
                queue = self._queue(state)
                continue
            return await self._publish_slot(slot)
        # queue khali - BANK fallback har din (3-layer system ka asli matlab)
        bank_result = await self._publish_bank()
        if bank_result:
            return bank_result
        try:
            proposals = await self._produce_with_bridge()
        except Exception as exc:
            errorbox.record_event("bridge_crash", self.work.name, f"{type(exc).__name__} - bridge gir gaya, agli cycle fresh")
            proposals = []
        if proposals:
            try:
                extra = await self._produce_with_bridge(bake=True)
                if extra:
                    self._bake_next(extra)
                await self._maybe_bake_bank()
            except Exception as exc:
                errorbox.record_event(
                    "ready_bake_fail",
                    self.work.name,
                    f"{type(exc).__name__} - slot khali rahega, agle cycle inline path",
                )
        return proposals

    async def _publish_bank(self) -> list[Proposal] | None:
        import content_bank
        import errorbox
        import state_store

        state = state_store.load()
        seen = (state.get("posted_slugs") or {}).get(self.work.name, [])
        blocked = _blocked_slugs(state)
        topic, body = content_bank.pop(self.work.name, list(set(seen) | blocked))
        if not body:
            return None
        slug = _slug_of(topic)
        fresh = state_store.load()
        history = fresh.setdefault("posted_slugs", {}).setdefault(self.work.name, [])
        hashes = fresh.setdefault("content_hashes", {}).setdefault(self.work.name, [])
        fp = _content_fp(body)
        if slug in history or fp in hashes:
            errorbox.record_event(
                "bank_publish_dupe",
                self.work.name,
                f"bank roti abhi-abhi publish ho chuki thi - discard: {topic[:50]}",
            )
            return None
        history.append(slug)
        del history[:-50]
        if fp not in hashes:
            hashes.append(fp)
            del hashes[:-20]
        state_store.save(fresh)
        errorbox.record_event(
            "bank_publish",
            self.work.name,
            f"bank day - freezer roti publish (bank clear hoti rahegi): {topic[:50]}",
        )
        body_p = with_promo(self.work.kind, body)
        proposal = Proposal(
            id="pending",
            job=self.work.name,
            title=f"{self.work.label}: {topic}",
            body=body_p,
            payload={"slug": slug, "content": body_p, "topic": topic},
            requires_approval=self.work.owner_approval,
        )
        try:
            extra = await self._produce_with_bridge(bake=True)
            if extra:
                self._bake_next(extra)
            await self._maybe_bake_bank()
        except Exception as exc:
            errorbox.record_event(
                "bank_refill_fail",
                self.work.name,
                f"{type(exc).__name__} - slot/bank agle cycle bharenge",
            )
        return [proposal]

    def _queue_full(self) -> bool:
        import state_store

        return len(self._queue(state_store.load())) >= READY_QUEUE_MAX

    async def _produce_with_bridge(self, bake: bool = False) -> list[Proposal]:
        import errorbox

        for attempt in range(1, BRIDGE_MAX + 1):
            if bake and self._queue_full():
                if attempt == 1:
                    return []
                break
            try:
                proposals = await self._produce(bake=bake)
            except Exception:
                proposals = []
            if proposals:
                if attempt > 1:
                    errorbox.record_event(
                        "gate_bridge_pass",
                        self.work.name,
                        f"attempt {attempt}/{BRIDGE_MAX} pe pass - queue ka rasta khul gaya",
                    )
                return proposals
            if attempt < BRIDGE_MAX:
                errorbox.record_event(
                    "gate_bridge",
                    self.work.name,
                    f"attempt {attempt}/{BRIDGE_MAX} fail - next candidate turant try (fresh topic, reject cooldown me)",
                )
        errorbox.record_event(
            "gate_bridge_stop",
            self.work.name,
            f"{BRIDGE_MAX} attempts me pass nahi hua - agli cycle fresh (quota bachaya)",
        )
        return []

    def _queue(self, state: dict) -> list:
        raw = (state.get("ready_queue") or {}).get(self.work.name)
        if isinstance(raw, list):
            return [s for s in raw if isinstance(s, dict)]
        if isinstance(raw, dict):
            return [raw]
        return []

    def _queue_drop(self) -> None:
        import state_store

        state = state_store.load()
        queue = self._queue(state)
        if queue:
            queue.pop(0)
        state.setdefault("ready_queue", {})[self.work.name] = queue
        state_store.save(state)

    def _slot_stale(self, state: dict, slot: dict) -> bool:
        history = (state.get("posted_slugs") or {}).get(self.work.name, [])
        hashes = (state.get("content_hashes") or {}).get(self.work.name, [])
        fp = _content_fp(str(slot.get("content") or ""))
        return str(slot.get("slug") or "") in history or fp in hashes

    async def _publish_slot(self, slot: dict) -> list[Proposal]:
        import errorbox
        import state_store

        topic = str(slot.get("topic") or "")
        raw_content = str(slot.get("content") or "")
        slug = str(slot.get("slug") or "")
        state = state_store.load()
        ready = state.setdefault("ready_queue", {})
        queue = self._queue(state)
        for i, item in enumerate(queue):
            if item.get("slug") == slug and item.get("topic") == topic:
                queue.pop(i)
                break
        ready[self.work.name] = queue
        state_store.save(state)
        if not raw_content or not slug:
            try:
                return await self._produce()
            except Exception as exc:
                errorbox.record_event("produce_crash", self.work.name, f"{type(exc).__name__} - slot gir gaya, agli cycle fresh")
                return []
        history = state.setdefault("posted_slugs", {}).setdefault(self.work.name, [])
        hashes = state.setdefault("content_hashes", {}).setdefault(self.work.name, [])
        fp = _content_fp(raw_content)
        if slug in history or fp in hashes:
            errorbox.record_event(
                "ready_slot_dupe",
                self.work.name,
                f"slot content dobara aa gaya - discard, fresh generate: {topic[:50]}",
            )
            state_store.save(state)
            try:
                return await self._produce()
            except Exception as exc:
                errorbox.record_event("produce_crash", self.work.name, f"{type(exc).__name__} - slot gir gaya, agli cycle fresh")
                return []
        history.append(slug)
        del history[:-50]
        if fp not in hashes:
            hashes.append(fp)
            del hashes[:-20]
        state_store.save(state)
        errorbox.record_event(
            "ready_queue_pop",
            self.work.name,
            f"pre-gated content instant publish (zero brains wait): {topic[:50]}",
        )
        body = with_promo(self.work.kind, raw_content)
        proposal = Proposal(
            id="pending",
            job=self.work.name,
            title=f"{self.work.label}: {topic}",
            body=body,
            payload={"slug": slug, "content": body, "topic": topic},
            requires_approval=self.work.owner_approval,
        )
        try:
            extra = await self._produce_with_bridge(bake=True)
            if extra:
                self._bake_next(extra)
            await self._maybe_bake_bank()
        except Exception as exc:
            errorbox.record_event(
                "ready_refill_fail",
                self.work.name,
                f"{type(exc).__name__} - slot agle cycle inline path se bharega",
            )
        return [proposal]

    def _bake_next(self, proposals: list) -> None:
        import errorbox
        import state_store

        if len(proposals) != 1:
            return
        payload = proposals[0].payload or {}
        raw_content = str(payload.get("raw_content") or payload.get("content") or "")
        topic = str(payload.get("topic") or "")
        slug = str(payload.get("slug") or "")
        if not raw_content or not slug:
            return
        state = state_store.load()
        hashes = (state.get("content_hashes") or {}).get(self.work.name, [])
        if _content_fp(raw_content) in hashes:
            return
        ready = state.setdefault("ready_queue", {})
        queue = self._queue(state)
        if len(queue) >= READY_QUEUE_MAX:
            return
        queue.append({"topic": topic, "content": raw_content, "slug": slug})
        ready[self.work.name] = queue
        state_store.save(state)
        errorbox.record_event(
            "ready_queue_fill",
            self.work.name,
            f"agle cycle ke liye pre-gated content ready (gates passed, bas post ka wait): {topic[:50]}",
        )

    async def _maybe_bake_bank(self) -> None:
        if random.random() >= 0.3:
            return
        try:
            await self._bake_evergreen()
        except Exception:
            pass

    async def _bake_evergreen(self) -> bool:
        import content_bank
        import errorbox

        prefix = f"{self.work.name}__"
        try:
            existing = {
                f[len(prefix):-3]
                for f in os.listdir(content_bank.BANK_DIR)
                if f.startswith(prefix) and f.endswith(".md")
            }
        except OSError:
            existing = set()
        base_pool = self.work.topics or [self.work.label]
        pool = [t for t in base_pool if _slug_of(t) not in existing]
        topic = random.choice(pool or base_pool)
        content = await self._evergreen_draft(topic)
        from llm import _reserve_needed

        survival = _reserve_needed()
        min_len = 200 if survival else 400
        if not content or len(content.strip()) < min_len:
            return False
        if survival:
            # R288 SURVIVAL BAKE: tank low + offline brains — strict quality gate skip,
            # sirf hard-gate (spam/broken check). Bank kabhi khali nahi rahega.
            from llm import _hard_gate

            hard = _hard_gate(content)
            if hard:
                errorbox.record_event(
                    "survival_bake_reject",
                    self.work.name,
                    f"hard-gate fail: {str(hard)[:100]}",
                )
                return False
            content_bank.store(self.work.name, topic, content)
            errorbox.record_event(
                "survival_bake",
                self.work.name,
                f"SURVIVAL bake (offline tank bhar rahe hai, hard-gate pass): {topic[:50]}",
            )
            return True
        from llm import polish_until_approved

        content, approved = await polish_until_approved(
            content, self.work.label, topic, big=self.work.name in BIG_BRAIN_JOBS
        )
        if not content or not approved:
            errorbox.record_event(
                "bank_bake_reject",
                self.work.name,
                f"evergreen draft gate pass nahi hua - freezer skip: {topic[:50]}",
            )
            return False
        content_bank.store(self.work.name, topic, content)
        errorbox.record_event(
            "bank_bake",
            self.work.name,
            f"freezer me fresh evergreen roti (koi date/time nahi): {topic[:50]}",
        )
        return True

    async def _evergreen_draft(self, topic: str) -> str:
        from llm import brain

        system = (
            f"You write EVERGREEN content for the '{self.work.label}' work of an "
            "automated online-earning system. This article will be stored as an "
            "emergency backup and may be published months from now. STRICT RULES: "
            "no dates, no time references (never 'today', 'this week', 'recently', "
            "'right now', any year), no news events, no trending references. Write "
            "about the topic timelessly so it reads perfectly whenever it is read. "
            "Same human practitioner voice: first-person, concrete details, specific "
            "numbers/tools/steps, one honest limitation or trade-off. Never open "
            "with generic AI phrasing. No emoji spam."
        )
        prompt = (
            f"Topic: {topic}\n"
            "Write complete ready-to-publish content in markdown. "
            "Start with a title heading."
        )
        try:
            return await brain(prompt, system=system, big=self.work.name in BIG_BRAIN_JOBS)
        except Exception as exc:
            import errorbox

            errorbox.record_error(
                self.work.name,
                f"evergreen draft fail: {type(exc).__name__}: {str(exc)[:120]}",
            )
            return ""

    async def _produce(self, bake: bool = False) -> list[Proposal]:
        import errorbox
        import state_store

        from radar import trending_topics

        fresh = await trending_topics(18)
        if not fresh:
            import errorbox

            errorbox.record_event(
                "stale_source", self.work.name, "trending radar khali - purane fallback topics use hue"
            )
        state_snapshot = state_store.load()
        seen = state_snapshot.get("posted_slugs", {}).get(self.work.name, [])
        blocked = _blocked_slugs(state_snapshot)
        taken = set(seen) | blocked
        pool = fresh or self.work.topics or [self.work.label]
        if self.work.name == "affiliate_deals":
            try:
                import deal_radar

                deal_pool = [
                    t
                    for t in deal_radar.draft_topics(3)
                    if _slug_of(t) not in taken
                ]
                if deal_pool:
                    pool = deal_pool + list(pool)
                    import errorbox

                    errorbox.record_event(
                        "deal_radar_topic",
                        self.work.name,
                        f"deal radar ke fresh drafts pehle: {deal_pool[0][:50]}",
                    )
            except Exception as exc:
                import errorbox

                errorbox.record_error(
                    "affiliate_deals",
                    f"deal radar draft read fail: {type(exc).__name__}: {str(exc)[:100]}",
                )
        open_pool = [c for c in pool if _slug_of(c) not in taken]
        if not open_pool:
            import radar as radar_mod

            refetch = await radar_mod.trending_topics(18, refresh=True)
            open_pool = [c for c in refetch if _slug_of(c) not in taken]
            if open_pool:
                import errorbox

                errorbox.record_event(
                    "topic_refetch",
                    self.work.name,
                    "radar cache-bypass se bilkul naye topics liye",
                )
        if not open_pool and self.work.topics:
            open_pool = [c for c in self.work.topics if _slug_of(c) not in taken]
            if open_pool:
                import errorbox

                errorbox.record_event(
                    "evergreen_topic",
                    self.work.name,
                    f"work ke evergreen topics me se naya: {open_pool[0][:50]}",
                )
        if not open_pool:
            generated = await _brain_topics(self.work, taken)
            open_pool = [t for t in generated if _slug_of(t) not in taken]
            if open_pool:
                import errorbox

                errorbox.record_event(
                    "brain_topic_gen",
                    self.work.name,
                    f"brain ne bilkul naye topics bane: {open_pool[0][:50]}",
                )
        if not open_pool:
            import errorbox

            errorbox.record_event(
                "topic_pool_exhausted",
                self.work.name,
                "charo sources se naya nahi mila - evergreen month-edition last resort (posting nahi rukegi)",
            )
            base_pool = self.work.topics or [self.work.label]
            open_pool = [
                f"{base_pool[self._index % len(base_pool)]} - "
                f"{datetime.now(timezone.utc).strftime('%b %Y')} edition"
            ]
        candidates = open_pool
        if self.work.name == "teepublic":
            return await self._propose_teepublic_batch(candidates, seen)
        topic = self._campaign_topic(state_store, candidates, seen)
        if not topic:
            topic = candidates[self._index % len(candidates)]
            for offset in range(len(candidates)):
                candidate = candidates[(self._index + offset) % len(candidates)]
                slug = re.sub(r"[^a-z0-9]+", "-", candidate.lower()).strip("-")[:60]
                if slug not in seen:
                    topic = candidate
                    break
                import errorbox

                errorbox.record_event("dupe_skip", self.work.name, f"repeat topic skip: {candidate[:50]}")
            self._index += 1
        if self.work.name == "wordpress":
            wp_slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
            if wp_slug in seen:
                import errorbox

                errorbox.record_event(
                    "wordpress_topic_dupe",
                    self.work.name,
                    f"topic pehle publish ho chuka: {topic[:50]} - round skip (suffix-republish nahi)",
                )
                return []
        content = await _draft_till_pass(self.work, topic)
        from_bank = False
        if not content:
            import content_bank

            bank_topic, bank_content = content_bank.pick(self.work.name, list(taken))
            if bank_content:
                topic, content = bank_topic, bank_content
                from_bank = True
                import errorbox

                errorbox.record_event(
                    "emergency_bank",
                    self.work.name,
                    f"brains down - emergency bank se post: {topic[:50]} (posting nahi rukegi)",
                )
        if not content:
            import errorbox

            errorbox.record_error(
                "no_draft",
                f"{self.work.name}: draft khali aaya aur bank khali - saare brains down/quota khatam?",
                heal="agle run me auto-retry",
            )
            return []
        approved = True
        if not from_bank:
            from llm import polish_until_approved

            content, approved = await polish_until_approved(
                content, self.work.label, topic, big=self.work.name in BIG_BRAIN_JOBS
            )
            if content and not approved:
                import errorbox

                errorbox.record_event(
                    "gate_reject",
                    self.work.name,
                    f"final gate reject (topic: {topic[:60]}) - post BLOCK",
                )
                errorbox.record_error(
                    self.work.name,
                    f"brains ne approve nahi kiya (topic: {topic[:60]}) - post BLOCK",
                    heal="agli cycle fresh topic se regen hoga",
                )
                _block_topic(state_store, topic, "final gate reject")
                return []
        if not content:
            import errorbox

            errorbox.record_event(
                "polish_empty",
                self.work.name,
                "draft polish fail-closed (brains down/gate block) - agli cycle auto-retry",
            )
            return []
        state = state_store.load()
        hashes = state.setdefault("content_hashes", {}).setdefault(self.work.name, [])
        fp = _content_fp(content)
        if fp in hashes:
            import errorbox

            errorbox.record_error(
                "dupe_content",
                f"{self.work.name}: same content dobara bana (topic: {topic[:50]}) - jab tak naya na aaye regen",
                heal="topics rotate + regen till fresh, round skip nahi",
            )
            stamp = datetime.now(timezone.utc).strftime("%b %d")
            retry_pool = [c for c in candidates if c != topic] + [f"{topic} - {stamp} update"]
            for attempt, alt in enumerate(retry_pool[:5], start=1):
                import errorbox

                errorbox.record_event("dupe_regen", self.work.name, f"attempt {attempt}: {alt[:50]}")
                topic = alt
                content = await _draft_till_pass(self.work, topic)
                if not content:
                    errorbox.record_error(
                        "no_draft",
                        f"{self.work.name}: dupe-regen attempt {attempt} khali aaya",
                        heal="agle run me auto-retry",
                    )
                    return []
                content, approved = await polish_until_approved(
                    content, self.work.label, topic, big=self.work.name in BIG_BRAIN_JOBS
                )
                if content and not approved:
                    errorbox.record_event(
                        "gate_reject",
                        self.work.name,
                        f"dupe-regen gate reject (topic: {topic[:60]}) - post BLOCK",
                    )
                    errorbox.record_error(
                        self.work.name,
                        f"brains ne approve nahi kiya (dupe-regen topic: {topic[:60]}) - post BLOCK",
                        heal="agli cycle fresh topic se regen hoga",
                    )
                    _block_topic(state_store, topic, "dupe-regen gate reject")
                    return []
                if not content:
                    import errorbox

                    errorbox.record_event(
                        "polish_empty",
                        self.work.name,
                        f"dupe-regen attempt {attempt} polish fail-closed (brains down) - agli cycle auto-retry",
                    )
                    return []
                fp = _content_fp(content)
                if fp not in hashes:
                    break
            else:
                errorbox.record_error(
                    "dupe_content",
                    f"{self.work.name}: 5 regen ke baad bhi similar - forced fresh post (round skip nahi hoga)",
                )
        slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
        state = state_store.load()
        hashes = state.setdefault("content_hashes", {}).setdefault(self.work.name, [])
        history = state.setdefault("posted_slugs", {}).setdefault(self.work.name, [])
        if slug in history:
            import errorbox

            errorbox.record_event(
                "dupe_slug",
                self.work.name,
                f"slug pehle use ho chuka tha: {slug[:60]} - unique suffix lagaya (overwrite nahi hoga)",
            )
            slug = f"{slug}-{uuid.uuid4().hex[:4]}"
        if not bake:
            if slug not in history:
                history.append(slug)
                del history[:-50]
            if fp not in hashes:
                hashes.append(fp)
                del hashes[:-20]
        state_store.save(state)
        raw_content = content
        content = with_promo(self.work.kind, content)
        return [
            Proposal(
                id="pending",
                job=self.work.name,
                title=f"{self.work.label}: {topic}",
                body=content,
                payload={"slug": slug, "content": content, "topic": topic, "raw_content": raw_content},
                requires_approval=self.work.owner_approval,
            )
        ]

    async def _propose_teepublic_batch(self, candidates: list, seen: list) -> list:
        import state_store

        state = state_store.load()
        history = state.setdefault("posted_slugs", {}).setdefault(self.work.name, [])
        topics: list = []
        slugs: list = []
        for offset in range(len(candidates)):
            if len(topics) >= 4:
                break
            candidate = candidates[(self._index + offset) % len(candidates)]
            slug = re.sub(r"[^a-z0-9]+", "-", candidate.lower()).strip("-")[:60]
            if slug in seen or slug in history or slug in slugs:
                import errorbox

                errorbox.record_event("dupe_skip", self.work.name, f"repeat topic skip: {candidate[:50]}")
                continue
            topics.append(candidate)
            slugs.append(slug)
        self._index += max(len(topics), 1)
        if not topics:
            import errorbox

            errorbox.record_event(
                "teepublic_batch_empty",
                self.work.name,
                "fresh topics nahi mile (sab dupe) - agli cycle radar se naye aayenge",
            )
            return []
        for slug in slugs:
            history.append(slug)
        del history[:-50]
        state_store.save(state)
        import errorbox

        errorbox.record_event("teepublic_batch", self.work.name, f"{len(topics)} designs: {topics[0][:40]} ...")
        body = "batch designs: " + " | ".join(t[:60] for t in topics)
        return [
            Proposal(
                id="pending",
                job=self.work.name,
                title=f"{self.work.label} x{len(topics)}",
                body=body,
                payload={"slug": slugs[0], "topics": topics, "slugs": slugs, "topic": topics[0], "content": body},
                requires_approval=self.work.owner_approval,
            )
        ]


def record_fingerprint(work: str, content: str) -> bool:
    import state_store

    state = state_store.load()
    hashes = state.setdefault("content_hashes", {}).setdefault(work, [])
    fp = _content_fp(content)
    if fp in hashes:
        return False
    hashes.append(fp)
    del hashes[:-20]
    state_store.save(state)
    return True


def build_work_agents(queue, notifier) -> list:
    import executors

    agents = []
    for work in CATALOG:
        agent = GenericWorkAgent(queue, notifier, work)
        agent.work_executor = executors.EXECUTORS.get(work.name, executors.DRAFT_EXECUTOR)
        agents.append(agent)
    return agents
