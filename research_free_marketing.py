import os
from datetime import datetime, timezone

import httpx

PROMPT = """You are the world's best growth marketer and distribution strategist, research brain for Saanchit Agents - an automated earning system (Telegram channel + blog + 20+ auto-posting channels) that must reach EVERY corner of the internet with ZERO budget, fully hands-free.

TASK: Produce the ultimate FREE MARKETING MASTER PLAN (write in Hinglish-friendly plain English, markdown):

1. EXHAUSTIVE CHANNEL MAP - every free, platform-allowed, ToS-safe, bot-postable distribution channel on the internet in Dec 2026: content platforms, social networks, forums, aggregators, directories, RSS relays, newsletters, video/audio platforms, developer communities, Q&A sites, bookmarking, syndication networks. For each: exact signup/API path, posting method (API/webhook/RSS/automation), rate limits, hands-free feasibility rating (1-5), audience size, and one-line verdict.
2. AUTOPILOT ARCHITECTURE - how ONE piece of content should fan-out automatically to 30+ places: hub-and-spoke design, RSS as the backbone, IFTTT/Zapier-free alternatives (open source, free), webhook chains, syndication best practices.
3. ZERO-COST GROWTH LOOPS - SEO + sitemap + search console, GitHub README funnels, Telegram directories, cross-linking loops, comment/value-drop strategies that are allowed, referral/invite mechanics.
4. WHAT TO AVOID - channels that ban bots, ToS traps, spam filters - a clear blacklist with reasons.
5. 30-DAY ROLLOUT PLAN - day-by-day priority order: what to set up first for fastest traffic, all hands-free except one-time approvals.
6. EARNING LAYER - how each traffic lane connects to the earning works (gumroad products, printify, affiliates, stars, sponsors) so visitors become customers automatically.

Be extremely specific and practical. No fluff. Every recommendation must be: free, allowed by the platform, automatable without a human after setup."""

URL = "https://api-inference.modelscope.cn/v1/chat/completions"
MODEL = "moonshotai/Kimi-K3.1-Pro"


def main() -> None:
    key = os.getenv("MODELSCOPE_API_KEY", "")
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out_dir = os.path.join("state", "research")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"free_marketing_{stamp}.md")
    if os.path.exists(out_path) and "JAWAB DE CHUKA" in open(out_path, encoding="utf-8").read():
        return
    header = (
        f"# FREE MARKETING MASTER PLAN — Kimi K3.1 Pro research ({stamp} UTC)\n\n"
        f"Brain: `{MODEL}` via ModelScope free API-Inference. Haal: "
    )
    if not key:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(header + "MODELSCOPE_API_KEY secret nahi mila - research run fail.\n")
        return
    kimi_status = "kimi 403 (Alibaba bind chahiye)"
    text = ""
    try:
        r = httpx.post(
            URL,
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": MODEL,
                "messages": [{"role": "user", "content": PROMPT}],
                "max_tokens": 16000,
                "temperature": 1.0,
                "top_p": 0.95,
            },
            timeout=420,
        )
        if r.status_code == 200:
            text = r.json()["choices"][0]["message"]["content"]
            kimi_status = "KIMI K3.1 PRO JAWAB DE CHUKA ✅"
    except Exception:
        pass
    if not text:
        import asyncio

        import llm

        try:
            text = asyncio.run(llm.brain(PROMPT, big=True))
            kimi_status = f"KIMI fail ({kimi_status}) - 21-BRAIN ARMY NE KIYA ✅"
        except Exception as exc:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(header + f"sab brains fail - {type(exc).__name__}: {exc} ({kimi_status})\n")
            return
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(header + kimi_status + "\n\n" + text + "\n")


if __name__ == "__main__":
    main()
