import os
import re

import config

BANK_DIR = os.getenv("BANK_DIR", "bank")
MAX_PER_WORK = 4
USED_KEEP = 10


def _slug_of(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:60]


def _file_slug(work: str, filename: str) -> str:
    prefix = f"{work}__"
    if filename.startswith(prefix) and filename.endswith(".md"):
        return filename[len(prefix):-3]
    return ""


def store(work: str, topic: str, content: str) -> None:
    if not content or len(content.strip()) < 200 or not _slug_of(topic):
        return
    try:
        os.makedirs(BANK_DIR, exist_ok=True)
        target = os.path.join(BANK_DIR, f"{work}__{_slug_of(topic)}.md")
        body = f"# {topic.strip()}\n\n{content.strip()}\n"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(body)
        files = [f for f in os.listdir(BANK_DIR) if f.startswith(f"{work}__")]
        files.sort(key=lambda f: os.path.getmtime(os.path.join(BANK_DIR, f)), reverse=True)
        for old in files[MAX_PER_WORK:]:
            try:
                os.remove(os.path.join(BANK_DIR, old))
            except OSError:
                pass
    except Exception:
        pass


def pop(work: str, taken, keep_floor: int = 1) -> tuple:
    try:
        files = sorted(
            (f for f in os.listdir(BANK_DIR) if f.startswith(f"{work}__") and f.endswith(".md")),
            key=lambda f: os.path.getmtime(os.path.join(BANK_DIR, f)),
        )
    except OSError:
        return "", ""
    import state_store

    state = state_store.load()
    used = set((state.get("content_bank_used") or {}).get(work) or [])
    taken_slugs = {_slug_of(t) for t in (taken or [])}
    eligible = []
    for filename in files:
        slug = _file_slug(work, filename)
        if not slug or slug in taken_slugs or slug in used:
            continue
        try:
            with open(os.path.join(BANK_DIR, filename), encoding="utf-8") as handle:
                body = handle.read().strip()
        except OSError:
            continue
        if len(body) < 200:
            continue
        eligible.append((filename, slug, body))
    if len(eligible) <= keep_floor:
        return "", ""
    filename, slug, body = eligible[0]
    match = re.match(r"#\s+(.+)", body)
    topic = match.group(1).strip() if match else slug.replace("-", " ")
    used_map = state.setdefault("content_bank_used", {})
    used_list = used_map.setdefault(work, [])
    if slug not in used_list:
        used_list.append(slug)
    del used_list[:-USED_KEEP]
    state_store.save(state)
    try:
        os.remove(os.path.join(BANK_DIR, filename))
    except OSError:
        pass
    return topic, body


def pick(work: str, taken) -> tuple:
    try:
        files = sorted(
            (f for f in os.listdir(BANK_DIR) if f.startswith(f"{work}__") and f.endswith(".md")),
            key=lambda f: os.path.getmtime(os.path.join(BANK_DIR, f)),
        )
    except OSError:
        return "", ""
    import state_store

    state = state_store.load()
    used = set((state.get("content_bank_used") or {}).get(work) or [])
    taken_slugs = {_slug_of(t) for t in (taken or [])}
    for filename in files:
        slug = _file_slug(work, filename)
        if not slug or slug in taken_slugs or slug in used:
            continue
        try:
            with open(os.path.join(BANK_DIR, filename), encoding="utf-8") as handle:
                body = handle.read().strip()
        except OSError:
            continue
        if len(body) < 200:
            continue
        match = re.match(r"#\s+(.+)", body)
        topic = match.group(1).strip() if match else slug.replace("-", " ")
        used_map = state.setdefault("content_bank_used", {})
        used_list = used_map.setdefault(work, [])
        if slug not in used_list:
            used_list.append(slug)
        del used_list[:-USED_KEEP]
        state_store.save(state)
        return topic, body
    return "", ""
