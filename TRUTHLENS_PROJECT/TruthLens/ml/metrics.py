def percent(a: int, b: int) -> float:
    if b <= 0:
        return 0.0
    return round((a / b) * 100.0, 2)

def label_percentages(counts: dict) -> dict:
    total = int(counts.get("total", 0))
    return {
        "real_pct": percent(int(counts.get("real", 0)), total),
        "fake_pct": percent(int(counts.get("fake", 0)), total),
        "uncertain_pct": percent(int(counts.get("uncertain", 0)), total),
    }
