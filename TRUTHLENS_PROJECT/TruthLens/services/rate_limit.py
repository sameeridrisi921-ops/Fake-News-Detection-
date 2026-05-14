import time

# Very simple in-memory limiter (good enough for college demo).
# If you deploy production, replace with Redis or DB-based limiter.
_BUCKET = {}

def allow(key: str, limit: int = 20, window_sec: int = 60) -> bool:
    now = time.time()
    b = _BUCKET.get(key)
    if not b:
        _BUCKET[key] = [now]
        return True

    # drop old
    b = [t for t in b if now - t <= window_sec]
    if len(b) >= limit:
        _BUCKET[key] = b
        return False

    b.append(now)
    _BUCKET[key] = b
    return True
