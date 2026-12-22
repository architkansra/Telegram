import json
import re
import subprocess


MIN_CLIP_SECONDS = 30.0
TARGET_CLIP_SECONDS = 60.0


def _text(camp: dict) -> str:
    return "\n".join(str(camp.get(key) or "") for key in ("rules", "description"))


def assessment(camp: dict) -> dict:
    text = _text(camp)
    hashtags = list(dict.fromkeys(re.findall(r"#[\w]{2,30}", text)))
    mentions = list(dict.fromkeys(re.findall(r"(?<![\w@])@([A-Za-z0-9_]{2,30})", text)))
    sources = {str(source) for source in camp.get("sources") or []}
    links = []
    for url in re.findall(r"https?://[^\s|)\]]+", text):
        url = url.rstrip(".,;")
        if url not in sources and url != camp.get("join_url"):
            links.append(url)
    if camp.get("join_url") and re.search(r"\b(link|website|bio)\b", text, re.I) and camp["join_url"] not in links:
        links.append(camp["join_url"])
    watermark = ""
    match = re.search(r"(?:watermark|logo)[^\n.]{0,100}?[\"'“]([^\"'”]+)[\"'”]", text, re.I)
    if match:
        watermark = match.group(1).strip()
    else:
        match = re.search(r"(?:watermark|logo)\s*(?:text)?\s*[:=-]\s*([A-Za-z0-9 #_-]{2,60})", text, re.I)
        if match:
            watermark = match.group(1).strip()
    disclosure_conflict = bool(re.search(
        r"don['’]t make it feel like an ad|no #ad|skip (?:the )?disclosure|hide (?:the )?ad|without (?:a )?disclosure|make it look organic",
        text,
        re.I,
    ))
    bought_engagement = bool(re.search(r"bought views|engagement groups?|VPN (?:tricks|use)|location tricks?", text, re.I))
    conflicts = []
    if disclosure_conflict:
        conflicts.append("Brief disclosure conflict; brand approval ya skip chahiye")
    if bought_engagement:
        conflicts.append("Bought engagement rules; campaign skip karo")
    return {
        "required_hashtags": hashtags,
        "required_mentions": mentions,
        "required_links": links,
        "watermark_text": watermark,
        "disclosure_conflict": disclosure_conflict,
        "bought_engagement": bought_engagement,
        "conflicts": conflicts,
    }


def caption_extras(camp: dict, caption: str) -> str:
    assessed = assessment(camp)
    missing = []
    lowered = caption.lower()
    for tag in assessed["required_hashtags"]:
        if tag.lower() not in lowered:
            missing.append(tag)
    for mention in assessed["required_mentions"]:
        if f"@{mention}" not in caption:
            missing.append(f"@{mention}")
    for link in assessed["required_links"]:
        if link not in caption:
            missing.append(link)
    return " ".join(missing)


def validate_caption(camp: dict, caption: str) -> list[str]:
    assessed = assessment(camp)
    errors = list(assessed["conflicts"])
    if not caption.lstrip().lower().startswith("#ad"):
        errors.append("Caption #ad se shuru nahi hota")
    missing = caption_extras(camp, caption)
    if missing:
        errors.append(f"Missing required items: {missing}")
    if re.search(r"\bnot an ad\b|\borganic\b", caption, re.I):
        errors.append("Caption me 'not an ad'/'organic' wording nahi honi chahiye")
    return errors


def validate_clip(camp: dict, clip_path: str, caption_path: str) -> tuple[list[str], list[str]]:
    errors = []
    warnings = []
    try:
        with open(caption_path, encoding="utf-8") as handle:
            errors.extend(validate_caption(camp, handle.read()))
    except OSError:
        errors.append("Caption file missing")
    try:
        probe = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height,duration,sample_aspect_ratio:format=duration",
                "-of",
                "json",
                clip_path,
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if probe.returncode == 0:
            payload = json.loads(probe.stdout)
            streams = payload.get("streams") or []
            if streams:
                width = streams[0].get("width")
                height = streams[0].get("height")
                if (width, height) != (1080, 1920):
                    errors.append(f"Clip size {width}x{height}, 1080x1920 chahiye")
                sar = streams[0].get("sample_aspect_ratio")
                if sar and sar not in ("1:1", "0:1", "N/A"):
                    errors.append(f"Clip SAR {sar}, 1:1 chahiye")
                elif not sar or sar in ("0:1", "N/A"):
                    warnings.append("Clip SAR verify nahi ho payi")
            duration_value = (payload.get("format") or {}).get("duration")
            if not duration_value and streams:
                duration_value = streams[0].get("duration")
            try:
                duration = float(duration_value)
            except (TypeError, ValueError):
                duration = None
            if duration is not None and duration < MIN_CLIP_SECONDS:
                errors.append(f"Clip duration {duration:.1f}s, kam se kam {MIN_CLIP_SECONDS:g}s chahiye")
            elif duration is not None and duration < TARGET_CLIP_SECONDS:
                warnings.append(f"Clip duration {duration:.1f}s, {TARGET_CLIP_SECONDS:g}s target se kam")
        else:
            warnings.append("ffprobe dimensions/duration verify nahi ho payi")
    except Exception:
        warnings.append("ffprobe unavailable; dimensions manually verify karo")
    return errors, warnings


def checklist(camp: dict) -> str:
    assessed = assessment(camp)
    lines = ["Campaign compliance checklist:"]
    if assessed["required_hashtags"]:
        lines.append(f"- Hashtags: {', '.join(assessed['required_hashtags'])}")
    if assessed["required_mentions"]:
        lines.append(f"- Mentions: {', '.join('@' + mention for mention in assessed['required_mentions'])}")
    if assessed["required_links"]:
        lines.append(f"- Links: {', '.join(assessed['required_links'])}")
    if assessed["watermark_text"]:
        lines.append(f"- Watermark/logo text: {assessed['watermark_text']}")
    lines.append("- Caption #ad se shuru ho aur paid disclosure on-screen ho")
    lines.extend(f"- {conflict}" for conflict in assessed["conflicts"])
    return "\n".join(lines)
