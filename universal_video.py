"""Universal public-video metadata probing through yt-dlp."""

import subprocess

SUPPORTED_DOMAINS = (
    "facebook.com",
    "vimeo.com",
    "dailymotion.com",
    "reddit.com",
    "streamable.com",
    "odysee.com",
    "rumble.com",
    "vm.tiktok.com",
)


def probe_video_url(url: str) -> dict | None:
    url = str(url or "").strip()
    if not url.startswith(("http://", "https://")):
        return None
    if not any(domain in url for domain in SUPPORTED_DOMAINS):
        return None
    try:
        proc = subprocess.run(
            [
                "yt-dlp",
                "--skip-download",
                "--print",
                "%(id)s\t%(title)s\t%(upload_date)s\t%(webpage_url)s",
                "--no-warnings",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if proc.returncode != 0:
            return None
        for line in proc.stdout.splitlines():
            parts = line.split("\t")
            if len(parts) < 4:
                continue
            video_id, title, published, webpage_url = parts[:4]
            if not video_id or video_id == "NA" or not title or title == "NA":
                continue
            return {
                "video_id": video_id,
                "title": title,
                "published": "" if published == "NA" else published,
                "url": webpage_url if webpage_url and webpage_url != "NA" else url,
                "kind": "universal",
            }
    except Exception:
        return None
    return None
