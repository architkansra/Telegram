"""PERSISTENT ALARM SYSTEM (R276) — alarm audio ke saath baar-baar bajta hai.

Jab tak user /alarmoff na dabaye, alarm har tick pe dobara ring karta hai:
  - beep audio (programmatically generated WAV, voice note ke roop me)
  - alarm text (kya kaam pending hai)

Ticker: har bot cycle + har poster micro-run (10 min) — state-driven,
run mare to bhi agle run pe alarm continue.

Storage: state/alarms.json — {alarm_id: {text, chat_id, interval_min,
next_ring_ts, created_ts, active}}
Audio: runtime pe generate hota hai (koi binary repo me nahi).
"""

import json
import math
import os
import struct
import time
import wave
from datetime import datetime, timezone

import config

ALARMS_PATH = os.path.join(config.STATE_DIR, "alarms.json")
BEEP_PATH = os.path.join(config.STATE_DIR, "alarm_beep.wav")
DEFAULT_INTERVAL_MIN = 5
MAX_RING_MIN = 120
MAX_ALARMS = 10


def _load() -> dict:
    try:
        with open(ALARMS_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save(alarms: dict) -> None:
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(ALARMS_PATH, "w", encoding="utf-8") as handle:
            json.dump(alarms, handle)
    except OSError:
        pass


def raise_alarm(alarm_id: str, text: str, chat_id: int | None = None, interval_min: int = DEFAULT_INTERVAL_MIN) -> bool:
    alarms = _load()
    existing = alarms.get(alarm_id)
    if existing and existing.get("active"):
        existing["text"] = text
        if chat_id:
            existing["chat_id"] = chat_id
        alarms[alarm_id] = existing
        _save(alarms)
        return False
    if len([a for a in alarms.values() if a.get("active")]) >= MAX_ALARMS:
        return False
    alarms[alarm_id] = {
        "text": text,
        "chat_id": chat_id or 0,
        "interval_min": interval_min,
        "next_ring_ts": time.time(),
        "created_ts": datetime.now(timezone.utc).isoformat(),
        "rings": 0,
        "active": True,
    }
    _save(alarms)
    return True


def stop_alarm(alarm_id: str | None = None, prefix: str = "") -> int:
    alarms = _load()
    stopped = 0
    for aid, alarm in alarms.items():
        match = (alarm_id and aid == alarm_id) or (prefix and aid.startswith(prefix))
        if match and alarm.get("active"):
            alarm["active"] = False
            alarm["stopped_ts"] = datetime.now(timezone.utc).isoformat()
            stopped += 1
    _save(alarms)
    return stopped


def active_alarms() -> dict:
    return {aid: a for aid, a in _load().items() if a.get("active")}


def _beep_wav() -> str:
    """Alarm beep WAV — 2s, alternating 880/1100 Hz tones (pure stdlib)."""
    if os.path.exists(BEEP_PATH):
        return BEEP_PATH
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        rate = 44100
        frames = b""
        for tone_hz in (880, 1100, 880, 1100):
            half_sec = rate // 2
            for i in range(half_sec):
                val = int(22000 * math.sin(2 * math.pi * tone_hz * (i / rate)))
                frames += struct.pack("<h", val)
        with wave.open(BEEP_PATH, "w") as handle:
            handle.setnchannels(1)
            handle.setsampwidth(2)
            handle.setframerate(rate)
            handle.writeframes(frames)
        return BEEP_PATH
    except Exception:
        return ""


async def send_beep(bot, chat_id: int) -> bool:
    """Alarm beep voice-note bhejo (Telegram sendVoice)."""
    path = _beep_wav()
    if not path or not bot or not chat_id:
        return False
    try:
        import httpx

        token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
        if not token:
            return False
        async with httpx.AsyncClient(timeout=60) as client:
            with open(path, "rb") as handle:
                response = await client.post(
                    f"https://api.telegram.org/bot{token}/sendVoice",
                    data={"chat_id": chat_id, "caption": "🚨 ALARM — /alarmoff se band karo"},
                    files={"voice": ("alarm.wav", handle, "audio/wav")},
                )
        return response.status_code == 200
    except Exception:
        return False


async def tick(bot=None) -> int:
    """Due alarms ring karo. Return: kitne ring hue."""
    import router

    alarms = _load()
    now = time.time()
    rang = 0
    changed = False
    for aid, alarm in alarms.items():
        if not alarm.get("active"):
            continue
        created = alarm.get("created_ts", "")
        try:
            age_min = (now - datetime.fromisoformat(created).timestamp()) / 60
        except Exception:
            age_min = 0
        if age_min > MAX_RING_MIN:
            alarm["active"] = False
            alarm["auto_stopped"] = f"{MAX_RING_MIN}min limit"
            changed = True
            continue
        if now < alarm.get("next_ring_ts", 0):
            continue
        chat_id = alarm.get("chat_id") or 0
        if not chat_id:
            route = router.get_route("manual") or {}
            chat_id = route.get("chat_id") or 0
        text = f"🚨🚨 ALARM ({aid}) — ring #{alarm.get('rings', 0) + 1}\n\n{alarm.get('text', '')}\n\n🔕 Band karne ke liye: /alarmoff"
        try:
            if chat_id:
                router.send_lane("manual", text, fallback_chat=str(chat_id))
                await send_beep(bot, chat_id)
            rang += 1
            alarm["rings"] = alarm.get("rings", 0) + 1
            alarm["next_ring_ts"] = now + alarm.get("interval_min", DEFAULT_INTERVAL_MIN) * 60
            changed = True
        except Exception:
            alarm["next_ring_ts"] = now + 60
            changed = True
    if changed:
        _save(alarms)
    return rang
