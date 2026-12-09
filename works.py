import re
import uuid
from dataclasses import dataclass, field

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
    Work("devto", "dev.to article", 21600, "article", ["DEVTO_API_KEY"],
         ["AI tools for passive income", "Freelancing with AI agents", "Automation side hustles"]),
    Work("hashnode", "Hashnode article", 43200, "article", ["HASHNODE_API_KEY"],
         ["AI agent workflows", "Zero-cost automation", "Developer productivity with AI"]),
    Work("pinterest", "Pinterest design pin", 43200, "design", ["PINTEREST_TOKEN"],
         ["Automation merch quote", "AI agents tee design", "Earning motivation design"]),
    Work("telegraph", "Telegraph article", 86400, "article", [],
         ["Passive income systems", "AI workflows", "Online earning basics"]),
    Work("wordpress", "WordPress post", 43200, "article",
         ["WORDPRESS_SITE_URL", "WORDPRESS_ACCESS_TOKEN"],
         ["Content automation", "Agent pipelines", "Creator economy"]),
    Work("bluesky", "Bluesky post", 21600, "post", ["BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"],
         ["AI agents", "Automation tips", "Earning online"]),
    Work("tumblr", "Tumblr post", 43200, "post", ["TUMBLR_CONSUMER_KEY"],
         ["Side hustles", "AI tools", "Digital products"]),
    Work("buttondown", "Newsletter issue", 604800, "digest", ["BUTTONDOWN_API_KEY"],
         ["Weekly AI earning digest", "Automation roundup", "Creator tools update"]),
    Work("telegram_channel", "Telegram channel post", 43200, "post", ["TELEGRAM_CHANNEL_ID"],
         ["AI earning tips", "Automation guides", "Tool recommendations"]),
    Work("stars_paid_media", "Stars paid content", 86400, "premium", ["TELEGRAM_CHANNEL_ID"],
         ["Premium automation guide", "Members-only playbook"]),
    Work("star_subscriptions", "Subscriber-only post", 604800, "premium", ["TELEGRAM_CHANNEL_ID"],
         ["Monthly deep dive", "Members roadmap"]),
    Work("suggested_posts", "Suggested posts checklist", 604800, "checklist", [],
         ["Enable Suggested Posts on channel"]),
    Work("ads_revenue", "Ads revenue checkpoint", 2592000, "checklist", [],
         ["Channel 1000+ subscribers status"]),
    Work("affiliate_deals", "Affiliate deal post", 43200, "deal", ["AMAZON_PARTNER_TAG"],
         ["Best AI tools deals", "Automation gear picks", "Book deals for creators"]),
    Work("printify", "POD design listing", 86400, "design", ["PRINTIFY_TOKEN"],
         ["Motivational quote tees", "AI humor merch", "Minimalist slogan designs"]),
    Work("itchio", "itch.io product", 604800, "product", ["ITCHIO_API_KEY"],
         ["Notion-style templates", "Prompt packs", "Indie toolkits"]),
    Work("gumroad", "Gumroad launch plan", 604800, "ebook", ["GUMROAD_ACCESS_TOKEN"],
         ["Beginner guide to AI income", "Automation playbook", "Agent prompt pack"]),
    Work("apify", "Apify actor spec", 2592000, "spec", ["APIFY_TOKEN"],
         ["Price tracker actor", "Deal scraper actor", "Review collector actor"]),
    Work("rapidapi", "RapidAPI listing", 2592000, "spec", [],
         ["Text tools API", "Content summarizer API"]),
    Work("github_sponsors", "Sponsors project update", 2592000, "checklist", [],
         ["Open-source tool release"]),
    Work("mini_app", "Mini App milestone", 2592000, "checklist", [],
         ["Storefront mini app build"]),
]

POST_LIMITS = {"post": 280, "deal": 280}


def make_draft(work: Work, topic: str) -> tuple[str, str]:
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
    if work.kind == "post":
        text = f"{topic}: automate it, approve it, earn from it. Full guide coming to the blog."
        content = f"{text}\n\n#automation #ai #sidehustle"
        return slug, content if len(content) <= POST_LIMITS["post"] else text[:280]
    if work.kind == "digest":
        content = (
            f"# {topic}\n\nThis week in automation and online earning:\n\n"
            "1. One new agent pipeline shipped\n"
            "2. Best tool we tested\n"
            "3. One actionable tip you can apply today\n"
        )
        return slug, content
    if work.kind == "premium":
        content = (
            f"# {topic} (Members only)\n\n"
            "Step-by-step playbook:\n\n"
            "1. Setup requirements\n"
            "2. The exact workflow agents run\n"
            "3. Approval checkpoints\n"
            "4. Monetization math\n"
        )
        return slug, content
    if work.kind == "checklist":
        content = (
            f"# {topic} — checklist\n\n"
            "- [ ] Account + API access verified\n"
            "- [ ] Bot permissions granted\n"
            "- [ ] Schedule configured in jobs.yaml\n"
            "- [ ] First approved run logged\n"
        )
        return slug, content
    if work.kind == "deal":
        tag = config.AMAZON_PARTNER_TAG
        link = f"https://www.amazon.com/dp/B0EXAMPLE?tag={tag}" if tag else "https://www.amazon.com/"
        content = (
            f"Deal pick: {topic}\n\n"
            f"Check it out here: {link}\n\n"
            "#deals #tools"
        )
        return slug, content[:280]
    if work.kind == "design":
        content = (
            f"# POD listing: {topic}\n\n"
            "Design text: see title\n"
            "Suggested products: classic tee, mug, sticker\n"
            "Tags: quote, minimalist, gift\n"
            "Publish target: Printify Pop-Up Store\n"
        )
        return slug, content
    if work.kind == "product":
        content = (
            f"# {topic}\n\nA ready-to-sell digital product draft.\n\n"
            "## What's inside\n- Curated templates\n- Quick start guide\n- Bonus checklist\n"
            "## Pricing\n- Launch: $9\n"
        )
        return slug, content
    if work.kind == "ebook":
        content = (
            f"# {topic}\n\n## Chapter plan\n"
            "1. Why this opportunity exists\n"
            "2. Tools setup (all free)\n"
            "3. The automated workflow\n"
            "4. First rupee roadmap\n"
            "5. Scaling with agents\n"
        )
        return slug, content
    if work.kind == "spec":
        content = (
            f"# {topic}\n\n## Input\n- target URL / parameters\n\n## Output\n- structured JSON\n\n"
            "## Pricing\n- pay per event\n\n## Platform\n- Apify Store / RapidAPI\n"
        )
        return slug, content
    content = (
        f"# {topic}\n\n"
        f"{topic} is one of the fastest growing opportunities online today.\n\n"
        "## Why it matters\n\n"
        "Agents can now handle the repetitive 90 percent, and your approval "
        "keeps the quality high.\n\n"
        "## Getting started\n\n"
        "1. Set up the free account and API key.\n"
        "2. Let agents draft the work.\n"
        "3. Approve from Telegram and publish.\n\n"
        "## Conclusion\n\n"
        "Start small, stay consistent, and let the system compound.\n"
    )
    return slug, content


BIG_BRAIN_JOBS = {"article", "gumroad", "itchio", "printify"}


async def make_ai_draft(work: Work, topic: str) -> str:
    from llm import brain
    from radar import research_brief

    big = work.name in BIG_BRAIN_JOBS
    brief = await research_brief()
    system = (
        f"You generate ready-to-publish content for the '{work.label}' work "
        "of an automated online-earning system. Content must be complete, "
        "specific and immediately usable."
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
    return await brain(prompt, system=system, big=big)


class GenericWorkAgent(BaseAgent):
    def __init__(self, queue, notifier, work: Work) -> None:
        super().__init__(queue, notifier, work.interval_seconds)
        self.name = work.name
        self.work = work
        self._index = 0

    async def propose(self) -> list[Proposal]:
        from radar import trending_topics

        fresh = await trending_topics()
        if fresh:
            topic = fresh[self._index % len(fresh)]
        elif self.work.topics:
            topic = self.work.topics[self._index % len(self.work.topics)]
        else:
            topic = self.work.label
        self._index += 1
        content = await make_ai_draft(self.work, topic)
        approved = False
        if content:
            from llm import polish_until_approved

            content, approved = await polish_until_approved(
                content, self.work.label, topic, big=self.work.name in BIG_BRAIN_JOBS
            )
        if not content:
            slug, content = make_draft(self.work, topic)
        else:
            slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
        content = with_promo(self.work.kind, content)
        return [
            Proposal(
                id="pending",
                job=self.work.name,
                title=f"{self.work.label}: {topic}",
                body=content,
                payload={"slug": slug, "content": content, "topic": topic},
                requires_approval=not approved,
            )
        ]


def build_work_agents(queue, notifier) -> list:
    import executors

    agents = []
    for work in CATALOG:
        agent = GenericWorkAgent(queue, notifier, work)
        agent.work_executor = executors.EXECUTORS.get(work.name, executors.DRAFT_EXECUTOR)
        agents.append(agent)
    return agents
