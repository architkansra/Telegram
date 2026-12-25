def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def overdue_seconds(name, interval_seconds, last_run, now):
    return now - _number((last_run or {}).get(name)) - _number(interval_seconds)


def is_due(name, interval_seconds, last_run, retry_after, now):
    retry_at = _number((retry_after or {}).get(name))
    if retry_at > now:
        return False
    return overdue_seconds(name, interval_seconds, last_run, now) >= 0


def defer_timeout(retry_after, name, interval_seconds, now):
    interval = max(0.0, _number(interval_seconds))
    backoff = min(300.0, max(30.0, interval))
    retry_after[name] = now + backoff
    return retry_after[name]


def clear_timeout(retry_after, name):
    (retry_after or {}).pop(name, None)
