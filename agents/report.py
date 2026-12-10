import datetime

import state_store
import works

from agents.base import BaseAgent
from approvals import Proposal

_IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))

_DAILY_JOBS = {"article": 14400, "social": 10800}


class DailyReportAgent(BaseAgent):
    name = "report"

    async def propose(self) -> list[Proposal]:
        now_ist = datetime.datetime.now(_IST)
        if now_ist.hour < 22:
            return []
        pending = self.queue.pending_ids()
        state = state_store.load()
        if state.get("last_daily_report") == now_ist.strftime("%Y-%m-%d"):
            return []
        today_state = state.get("today", {})
        if today_state.get("date") != state_store.today_date():
            today_state = {}
        counts = today_state.get("counts", {})
        posted = today_state.get("posted", {})
        failed = today_state.get("failed", {})
        draft = today_state.get("draft", {})
        last_link = today_state.get("last_link", {})

        body = f"\U0001f4ca DAILY REPORT \u2014 {now_ist.strftime('%d %b %Y')}\n\n"
        body += f"\U0001f4dd PENDING APPROVALS: {len(pending)}\n"
        body += "\U0001f517 = last published link\n\n"

        rows = []
        for work in works.CATALOG:
            rows.append((work.name, work.interval_seconds))
        for job, interval in _DAILY_JOBS.items():
            rows.append((job, interval))

        total_planned = 0.0
        total_posted = 0
        total_failed = 0
        total_draft = 0
        body += "\U0001f9ee PLANNED vs SUCCESSFUL (har website)\n\n"
        for number, (job, interval) in enumerate(rows, 1):
            planned = round(86400 / interval, 1)
            p = posted.get(job, 0)
            f = failed.get(job, 0)
            d = draft.get(job, 0)
            sent = counts.get(job, 0)
            total_planned += planned
            total_posted += p
            total_failed += f
            total_draft += d
            if interval >= 86400:
                days = interval / 86400
                days_s = f"{days:g}"
                freq = f"({days_s} din me 1)"
            else:
                freq = f"(din me {planned:g})"
            if p >= planned:
                mark = "\u2705"
            elif p > 0:
                mark = "\u26a1"
            elif sent:
                mark = "\u26a0\ufe0f"
            else:
                mark = "\u23f3"
            body += f"{number}. {mark} {job} \u2014 planned {planned:g}, posted {p}"
            if f:
                body += f", failed {f}"
            if d:
                body += f", draft {d}"
            body += f" {freq}\n"
            link = last_link.get(job, "")
            if link:
                body += f"   \U0001f517 {link}\n"
        body += "\n"

        total_planned = round(total_planned, 1)
        attempted = total_posted + total_failed + total_draft
        rate = round(100 * total_posted / attempted) if attempted else 0
        body += "\U0001f4c8 AAJ KA SCORE\n"
        body += f"\U0001f4e4 Bhejne the: {total_planned:g}\n"
        body += f"\u2705 Successful: {total_posted}\n"
        body += f"\u26a0\ufe0f Failed: {total_failed}\n"
        body += f"\U0001f4dd Draft: {total_draft}\n"
        body += f"\U0001f3af Success rate: {rate}%\n"
        return [
            Proposal(
                id="pending",
                job=self.name,
                title="Daily Report",
                body=body,
                requires_approval=False,
            )
        ]

    async def execute(self, proposal: Proposal) -> str:
        import datetime as _dt

        state = state_store.load()
        state["last_daily_report"] = _dt.datetime.now(_IST).strftime("%Y-%m-%d")
        state_store.save(state)
        return "report sent"
